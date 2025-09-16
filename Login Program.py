a = str(input("안녕하세요. 회원가입을 하시겠습니까?(네, 아니요)>"))

if a == "네":
    ID = input("아이디를 입력하세오.>")
    PAXX = input("비밀번호를 입력하세오.>")
    b = str(input("안녕하세요. 로그인을 하시겠습니까?(네, 아니요)>"))
    
    if b == "네":
        LOGID = input("아이디를 입력하세요.>")
        
        if LOGID == ID:
            LOGPAXX = input("비밀번호를 입력하세요.>")
            
            if LOGPAXX == PAXX:
                print("로그인 하셨습니다.")
            
            else:
                print("존재하지 않는 비밀번호 입니다.")
        
        else:
            print("존재하지 않는 아이디 입니다.")
    
    else:
        print("안녕히가세요")

else:
    print("안녕히가세요")