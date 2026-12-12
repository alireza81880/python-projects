from winreg import *

def di_cdrom():
    keyVal=r'SYSTEM\CurrentControlSet\Services\mouclass'#r یعنی به عنوان ادرس بشناس
    try:
        key=OpenKey(HKEY_LOCAL_MACHINE,keyVal,0,KEY_ALL_ACCESS)
    except:
        key=CreateKey(HKEY_LOCAL_MACHINE,keyVal)# اگز نبود ایجاد کنه
    SetValueEx=(key,  "start",0,REG_DWORD, 4)# برای کلید استارت ست میکنه 
    CloseKey(key)#و میبنده
di_cdrom()