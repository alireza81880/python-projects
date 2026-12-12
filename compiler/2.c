    while (index < length) {
        char c = token[index];

     
        switch (state) {
            
            case 0:
            
                if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')) {
                    state = 1; 
                } else {
                    state = -1; 
                }
                break;

            case 1:
               
                if ((c >= 'a' && c <= 'z') || 
                    (c >= 'A' && c <= 'Z') || 
                    (c >= '0' && c <= '9') || 
                    c == '_') {
                    state = 1; 
                } else {
                    state = -1; 
                }
                break;

            case -1:
         
                return false;
        }

        index++; 
    }

    if (state == 1) {
        return true;
    } else {
        return false;
    }
