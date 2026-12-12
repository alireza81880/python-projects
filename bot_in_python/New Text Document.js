// حافظه تجمیع آلبوم‌ها و ذخیره پیش‌نویس‌ها
const mediaGroups = new Map();
const draftStorage = new Map();

export default {
  async fetch(request, env, ctx) {
    if (request.method !== "POST") {
      return new Response("Bot is active!", { status: 200 });
    }

    try {
      const update = await request.json();

      // ۱. کلیک روی دکمه تایید / لغو
      if (update.callback_query) {
        ctx.waitUntil(handleCallback(update.callback_query, env));
        return new Response("OK", { status: 200 });
      }

      const msg = update.message || update.channel_post;
      if (!msg) return new Response("OK", { status: 200 });

      // جلوگیری از لوپ
      if (msg.from && msg.from.is_bot) return new Response("OK", { status: 200 });
      if (String(msg.chat.id) === String(env.TEST_CHANNEL_ID)) return new Response("OK", { status: 200 });

      let item = null;
      if (msg.photo && msg.photo.length > 0) {
        item = { type: "photo", media: msg.photo[msg.photo.length - 1].file_id };
      } else if (msg.video) {
        item = { type: "video", media: msg.video.file_id };
      }

      const rawText = msg.caption || msg.text || "";

      // ۲. تجمیع آلبوم‌ها (media_group_id)
      if (msg.media_group_id) {
        const groupId = msg.media_group_id;
        if (!mediaGroups.has(groupId)) {
          mediaGroups.set(groupId, { items: [], text: "" });

          ctx.waitUntil(
            new Promise((resolve) => {
              setTimeout(async () => {
                const groupData = mediaGroups.get(groupId);
                mediaGroups.delete(groupId);
                if (groupData && groupData.items.length > 0) {
                  await processAndSendDraft(groupData.items, groupData.text, env);
                }
                resolve();
              }, 2500);
            })
          );
        }

        const current = mediaGroups.get(groupId);
        if (item) current.items.push(item);
        if (rawText) current.text = rawText;

      } else {
        // ۳. پیام‌های تکی
        const items = item ? [item] : [];
        ctx.waitUntil(processAndSendDraft(items, rawText, env));
      }

      return new Response("OK", { status: 200 });
    } catch (err) {
      console.error("Worker Global Error:", err);
      return new Response("Error", { status: 500 });
    }
  }
};

// ==========================================
// پردازش و ارسال پیش‌نویس به کانال تست
// ==========================================
async function processAndSendDraft(items, rawText, env) {
  const smartCaption = await generateSmartCaption(rawText || "کالکشن جدید مدالبسه", env);
  const targetChat = env.TEST_CHANNEL_ID;
  const draftId = `d_${Date.now()}`;

  // ذخیره ساختار پیش‌نویس در حافظه موقت برای ارسال به بله و تلگرام
  draftStorage.set(draftId, {
    items: JSON.parse(JSON.stringify(items)),
    caption: smartCaption
  });

  if (items.length > 1) {
    items[0].caption = smartCaption;
    const albumRes = await sendTelegram("sendMediaGroup", {
      chat_id: targetChat,
      media: items
    }, env.TELEGRAM_BOT_TOKEN);

    const albumJson = await albumRes.json();
    let messageIds = [];
    if (albumJson.ok && Array.isArray(albumJson.result)) {
      messageIds = albumJson.result.map(m => m.message_id);
    }

    await sendTelegram("sendMessage", {
      chat_id: targetChat,
      text: "👆 **پیش‌نویس آلبوم بالا آماده شد.** آیا تایید می‌کنید؟",
      parse_mode: "Markdown",
      reply_markup: {
        inline_keyboard: [
          [{ text: "✅ تایید و انتشار (تلگرام + بله)", callback_data: `pub_album:${draftId}:${messageIds.join(",")}` }],
          [{ text: "❌ لغو", callback_data: "cancel" }]
        ]
      }
    }, env.TELEGRAM_BOT_TOKEN);

  } else if (items.length === 1) {
    const method = items[0].type === "video" ? "sendVideo" : "sendPhoto";
    const payload = {
      chat_id: targetChat,
      caption: smartCaption,
      reply_markup: {
        inline_keyboard: [
          [{ text: "✅ تایید و انتشار (تلگرام + بله)", callback_data: `pub_single:${draftId}:${items[0].type}` }],
          [{ text: "❌ لغو", callback_data: "cancel" }]
        ]
      }
    };
    payload[items[0].type] = items[0].media;
    await sendTelegram(method, payload, env.TELEGRAM_BOT_TOKEN);

  } else if (rawText) {
    await sendTelegram("sendMessage", {
      chat_id: targetChat,
      text: smartCaption,
      reply_markup: {
        inline_keyboard: [
          [{ text: "✅ تایید و انتشار (تلگرام + بله)", callback_data: `pub_text:${draftId}` }],
          [{ text: "❌ لغو", callback_data: "cancel" }]
        ]
      }
    }, env.TELEGRAM_BOT_TOKEN);
  }
}

// ==========================================
// پاسخ به دکمه‌های تایید / لغو و انتشار همزمان
// ==========================================
async function handleCallback(cb, env) {
  const data = cb.data;
  const msg = cb.message;
  const mainChannel = env.MAIN_CHANNEL_ID;
  const testChat = env.TEST_CHANNEL_ID;

  if (data.startsWith("pub_album:")) {
    const parts = data.split(":");
    const draftId = parts[1];
    const messageIds = (parts[2] || "").split(",").map(id => parseInt(id.trim())).filter(Boolean);

    // ۱. کپی یکپارچه آلبوم در تلگرام
    if (messageIds.length > 0) {
      await sendTelegram("copyMessages", {
        chat_id: mainChannel,
        from_chat_id: testChat,
        message_ids: messageIds
      }, env.TELEGRAM_BOT_TOKEN);
    }

    // ۲. ارسال آلبوم یا تصویر شاخص به بله
    const draft = draftStorage.get(draftId);
    if (env.BALE_BOT_TOKEN && env.BALE_CHANNEL_ID && draft) {
      for (let i = 0; i < draft.items.length; i++) {
        const item = draft.items[i];
        const caption = (i === 0) ? draft.caption : "";
        await forwardMediaToBale(item.type, item.media, caption, env);
      }
      draftStorage.delete(draftId);
    }

    await sendTelegram("editMessageText", {
      chat_id: msg.chat.id,
      message_id: msg.message_id,
      text: "🚀 **آلبوم با موفقیت در کانال تلگرام و بله منتشر شد!**",
      parse_mode: "Markdown"
    }, env.TELEGRAM_BOT_TOKEN);

    await sendTelegram("answerCallbackQuery", { callback_query_id: cb.id, text: "منتشر شد!" }, env.TELEGRAM_BOT_TOKEN);

  } else if (data.startsWith("pub_single:")) {
    const parts = data.split(":");
    const draftId = parts[1];

    // ۱. کپی پیام در تلگرام
    await sendTelegram("copyMessage", {
      chat_id: mainChannel,
      from_chat_id: testChat,
      message_id: msg.message_id
    }, env.TELEGRAM_BOT_TOKEN);

    // ۲. ارسال به بله
    const draft = draftStorage.get(draftId);
    if (env.BALE_BOT_TOKEN && env.BALE_CHANNEL_ID && draft && draft.items.length > 0) {
      const item = draft.items[0];
      await forwardMediaToBale(item.type, item.media, draft.caption, env);
      draftStorage.delete(draftId);
    }

    await sendTelegram("editMessageReplyMarkup", {
      chat_id: msg.chat.id,
      message_id: msg.message_id,
      reply_markup: {
        inline_keyboard: [[{ text: "🚀 منتشر شد در تلگرام و بله", callback_data: "done" }]]
      }
    }, env.TELEGRAM_BOT_TOKEN);

    await sendTelegram("answerCallbackQuery", { callback_query_id: cb.id, text: "منتشر شد!" }, env.TELEGRAM_BOT_TOKEN);

  } else if (data.startsWith("pub_text:")) {
    const draftId = data.split(":")[1];
    const draft = draftStorage.get(draftId);
    const postText = draft ? draft.caption : msg.text;

    // ۱. ارسال متن به تلگرام
    await sendTelegram("sendMessage", {
      chat_id: mainChannel,
      text: postText
    }, env.TELEGRAM_BOT_TOKEN);

    // ۲. ارسال متن به بله
    if (env.BALE_BOT_TOKEN && env.BALE_CHANNEL_ID) {
      await sendToBale("sendMessage", {
        chat_id: env.BALE_CHANNEL_ID,
        text: postText
      }, env);
    }

    await sendTelegram("editMessageText", {
      chat_id: msg.chat.id,
      message_id: msg.message_id,
      text: "🚀 **متن با موفقیت در تلگرام و بله منتشر شد!**",
      parse_mode: "Markdown"
    }, env.TELEGRAM_BOT_TOKEN);

    await sendTelegram("answerCallbackQuery", { callback_query_id: cb.id, text: "منتشر شد!" }, env.TELEGRAM_BOT_TOKEN);

  } else if (data === "cancel") {
    await sendTelegram("editMessageText", {
      chat_id: msg.chat.id,
      message_id: msg.message_id,
      text: "⛔️ انتشار لغو شد."
    }, env.TELEGRAM_BOT_TOKEN);

    await sendTelegram("answerCallbackQuery", { callback_query_id: cb.id, text: "لغو شد." }, env.TELEGRAM_BOT_TOKEN);
  }
}

// ==========================================
// انتقال مستقیم فایل مدیا از تلگرام به بله
// ==========================================
async function forwardMediaToBale(type, fileId, caption, env) {
  try {
    const fileInfoRes = await sendTelegram("getFile", { file_id: fileId }, env.TELEGRAM_BOT_TOKEN);
    const fileInfo = await fileInfoRes.json();

    if (fileInfo.ok && fileInfo.result?.file_path) {
      const fileUrl = `https://api.telegram.org/file/bot${env.TELEGRAM_BOT_TOKEN}/${fileInfo.result.file_path}`;
      
      // دانلود استریم فایل از سرور تلگرام
      const fileResponse = await fetch(fileUrl);
      const fileBlob = await fileResponse.blob();

      // ساخت فرم ارسالی چندبخشی (Multipart FormData) برای API بله
      const formData = new FormData();
      formData.append("chat_id", env.BALE_CHANNEL_ID);
      formData.append(type === "video" ? "video" : "photo", fileBlob, type === "video" ? "video.mp4" : "image.jpg");
      if (caption) {
        formData.append("caption", caption);
      }

      const method = type === "video" ? "sendVideo" : "sendPhoto";
      const baleUrl = `https://tapi.bale.ai/bot${env.BALE_BOT_TOKEN.trim()}/${method}`;

      const res = await fetch(baleUrl, {
        method: "POST",
        body: formData
      });
      const resJson = await res.json();
      console.log("Bale Upload Response:", JSON.stringify(resJson));
    }
  } catch (err) {
    console.error("forwardMediaToBale Error:", err);
  }
}

// ==========================================
// هوش مصنوعی Gemini و Fallback
// ==========================================
// ==========================================
// موتور هوش مصنوعی Gemini و Fallback
// ==========================================
// موتور هوش مصنوعی با Gemini 3.7 Flash
// ==========================================
async function generateSmartCaption(rawInfo, env) {

  console.log("========== generateSmartCaption START ==========");
  console.log("GEMINI KEY EXISTS:", !!env.GEMINI_API_KEY);
  console.log("GROQ KEY EXISTS:", !!env.GROQ_API_KEY);
  console.log("RAW INFO:", rawInfo);

  
  const prompt = `تو کپی‌رایتر ارشد فروشگاه پوشاک «مدالبسه» هستی.
بر اساس اطلاعات خام زیر، یک کپشن فروشگاهی تلگرامی جذاب و شیک برای لباس بساز.
قوانین:
- فقط زبان فارسی بنویس.
- از ستاره (**) یا کلمات انگلیسی استفاده نکن.
- متن باید منظم و با ایموجی‌های مناسب باشد.

اطلاعات ورودی:
${rawInfo}

قالب خروجی دقیق:
✨ [عنوان شیک و جذاب برای کار]

مشخصات کار:
• جنس پارچه: [جنس یا ویژگی پارچه]
• مدل و تن‌خور: [مدل لباس]
• سایزبندی: [سایزها]
• رنگ‌بندی: [رنگ‌ها]

📌 کد محصول: [در صورت وجود]
💰 قیمت: [در صورت وجود]

🛒 ثبت سفارش آسان: @mode_albasehbot
📍 خرید حضوری: مشهد، بلوار توس، توس ۵۵، شافعی ۸، مدالبسه
📦 ارسال سریع به سراسر کشور`;

  // ۱. فراخوانی مدل رسمی Gemini 3.7 Flash

if (env.GEMINI_API_KEY) { 
  console.log("========== CALLING GEMINI ==========");
  console.log("Gemini API Key exists:", !!env.GEMINI_API_KEY);
  try { const apiKey = env.GEMINI_API_KEY.trim();
     const url = `https://generativelanguage.googleapis.com/v1beta/models/` + `gemini-3.7-flash:generateContent?key=${encodeURIComponent(apiKey)}`; 
     const res = await fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ contents: [ { role: "user", parts: [ { text: prompt } ] } ], generationConfig: { maxOutputTokens: 600 } }) });
     console.log("Gemini HTTP Status:", res.status);
     const resText = await res.text(); let resJson; try { resJson = JSON.parse(resText); } catch { console.error("Gemini returned non-JSON:", resText); resJson = null; } if (res.ok) { const text = resJson?.candidates?.[0]?.content?.parts ?.map(part => part.text || "") .join("") .trim(); if (text) { console.log("SUCCESS: Gemini 3.7 Flash"); return text.replace(/\*\*/g, "").trim(); } console.error( "Gemini response did not contain text:", JSON.stringify(resJson) ); } else { console.error( "Gemini API Error:", res.status, res.statusText, JSON.stringify(resJson) ); } } catch (err) { console.error("Gemini Exception:", err?.message || err); } } else { console.error("GEMINI_API_KEY is not configured"); }

  // ۲. پشتیبان پرسرعت Groq
  if (env.GROQ_API_KEY) { 
    console.log("========== CALLING GROQ ==========");
    try { const res = await fetch( "https://api.groq.com/openai/v1/chat/completions", { method: "POST", headers: { "Authorization": `Bearer ${env.GROQ_API_KEY.trim()}`, "Content-Type": "application/json" }, body: JSON.stringify({ model: "llama-3.3-70b-versatile", messages: [ { role: "user", content: prompt } ], temperature: 0.2, max_tokens: 500 }) } ); 
    console.log("Groq HTTP Status:", res.status);
    const resText = await res.text(); let resJson; try { resJson = JSON.parse(resText); } catch { console.error("Groq returned non-JSON:", resText); resJson = null; } if (res.ok) { const text = resJson?.choices?.[0]?.message?.content?.trim(); if (text) { console.log("SUCCESS: Groq fallback"); return text.replace(/\*\*/g, "").trim(); } console.error( "Groq response did not contain text:", JSON.stringify(resJson) ); } else { console.error( "Groq API Error:", res.status, res.statusText, JSON.stringify(resJson) ); } } catch (err) { console.error("Groq Exception:", err?.message || err); } } else { console.error("GROQ_API_KEY is not configured"); }

  // ۳. متن پیش‌فرض پویا بر اساس ورودی
  return `✨ کالکشن جدید مدالبسه\n\nمشخصات کار:\n${rawInfo}\n\n🛒 ثبت سفارش آسان: @mode_albasehbot\n📍 خرید حضوری: مشهد، بلوار توس، توس ۵۵، شافعی ۸، مدالبسه\n📦 ارسال سریع به سراسر کشور`;
}
// ==========================================
// توابع ارتباط با تلگرام و بله
// ==========================================
// ==========================================
// ارسال آلبوم یکپارچه و فایل‌ها به بله
// ==========================================
async function sendAlbumToBale(items, caption, env) {
  if (!env.BALE_BOT_TOKEN || !env.BALE_CHANNEL_ID || !items || items.length === 0) return;

  try {
    const photos = items.filter(i => i.type === "photo");
    const videos = items.filter(i => i.type === "video");

    // ۱. اگر ویدیو وجود دارد، ابتدا ویدیو به همراه کپشن ارسال می‌شود
    if (videos.length > 0) {
      await forwardSingleMediaToBale("video", videos[0].media, caption, env);
      
      // اگر در کنار ویدیو عکس هم وجود دارد، عکس‌ها به صورت آلبوم زیر آن فرستاده می‌شوند
      if (photos.length > 0) {
        await sendPhotoGroupToBale(photos, "", env);
      }
      return;
    }

    // ۲. اگر فقط تصویر است، همه در یک آلبوم واحد ارسال می‌شوند
    if (photos.length > 1) {
      await sendPhotoGroupToBale(photos, caption, env);
    } else if (photos.length === 1) {
      await forwardSingleMediaToBale("photo", photos[0].media, caption, env);
    }
  } catch (err) {
    console.error("sendAlbumToBale Error:", err);
  }
}

// ارسال بسته چندتایی عکس به بله با sendMediaGroup
async function sendPhotoGroupToBale(photos, caption, env) {
  const mediaArray = [];

  for (let i = 0; i < photos.length; i++) {
    const fileInfoRes = await sendTelegram("getFile", { file_id: photos[i].media }, env.TELEGRAM_BOT_TOKEN);
    const fileInfo = await fileInfoRes.json();

    if (fileInfo.ok && fileInfo.result?.file_path) {
      const fileUrl = `https://api.telegram.org/file/bot${env.TELEGRAM_BOT_TOKEN}/${fileInfo.result.file_path}`;
      const item = {
        type: "photo",
        media: fileUrl
      };
      if (i === 0 && caption) {
        item.caption = caption;
      }
      mediaArray.push(item);
    }
  }

  if (mediaArray.length > 0) {
    const baleUrl = `https://tapi.bale.ai/bot${env.BALE_BOT_TOKEN.trim()}/sendMediaGroup`;
    await fetch(baleUrl, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        chat_id: env.BALE_CHANNEL_ID,
        media: mediaArray
      })
    });
  }
}

// ارسال تکی فایل با Multipart FormData
async function forwardSingleMediaToBale(type, fileId, caption, env) {
  const fileInfoRes = await sendTelegram("getFile", { file_id: fileId }, env.TELEGRAM_BOT_TOKEN);
  const fileInfo = await fileInfoRes.json();

  if (fileInfo.ok && fileInfo.result?.file_path) {
    const fileUrl = `https://api.telegram.org/file/bot${env.TELEGRAM_BOT_TOKEN}/${fileInfo.result.file_path}`;
    const fileResponse = await fetch(fileUrl);
    const fileBlob = await fileResponse.blob();

    const formData = new FormData();
    formData.append("chat_id", env.BALE_CHANNEL_ID);
    formData.append(type === "video" ? "video" : "photo", fileBlob, type === "video" ? "video.mp4" : "image.jpg");
    if (caption) {
      formData.append("caption", caption);
    }

    const method = type === "video" ? "sendVideo" : "sendPhoto";
    const baleUrl = `https://tapi.bale.ai/bot${env.BALE_BOT_TOKEN.trim()}/${method}`;

    await fetch(baleUrl, {
      method: "POST",
      body: formData
    });
  }
}

async function sendTelegram(method, payload, token) {
  const url = `https://api.telegram.org/bot${token}/${method}`;
  return await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
}