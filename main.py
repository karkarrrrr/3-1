users = []
scores = []

def add_user():
    user =  input("학생이름을 말해주세요: ")
    if user in users:
        print("이미 등록된 학생입니다.")
        return
    users.append(user)
    while True:
        try:
            score = int(input("학생의 점수를 알려주세요: "))
            scores.append(score)
            break
        except ValueError:
            print("숫자만 입력하세요")
def show_users():
    for i in range(len(users)):
        print(f"이름:{users[i]} 점수:{scores[i]}")

def scarch_user():
    scarch_user = input("검색할 이름: ")
    found = False
    for i in range(len(users)):
        if users[i] == scarch_user:
            print(f"검색결과 {users[i]}의 점수는{scores[i]}")
            found = True
            break
    if found == False:
        print("찾으시는 학생은 없습니다")

def del_users():
    del_user = input("삭제할 학생: ")
    found = False
    for i in range(len(users)):
        if users[i] == del_user:
            del users[i]
            del scores[i]
            found = True
            print(f"{del_user}삭제 완료")
            break
    if found == False:
        print("삭제할 대상이 없습니다")     

def avg_student():
    total = 0
    for i in range(len(scores)):
        total += scores[i]
    
    if len(scores) == 0:
        print("등록된 학생이 없습니다")
    else:
        avg = total/len(scores)
        print(f"등록된 학생의 평균값은{avg}입니다")

def update_scores():
    update_score = input("수정할 학생입력: ")
    found = False
    for i in range(len(users)):
        if users[i]==update_score:
            while True:
                try:
                    new_score = int(input("수정할 점수를 입력하세요"))
                    scores[i] = new_score
                    found = True
                    print(f"{update_score}의 점수가 {new_score}점으로 수정되었습니다.")
                    break
                except ValueError:
                    print("숫자만 입력하세요")
            break
    if found == False:
        print("수정할 대상이 없습니다")

def best_student():

    if len(scores) == 0:
        print("등록된 학생이 없습니다")
        return
    
    max_score = scores[0]
    best_name = users[0]

    for i in range(1, len(scores)):
        if scores[i]> max_score:
            max_score = scores[i]
            best_name = users[i]

    print(f"최고 점수 학생: {best_name}")
    print(f"점수: {max_score}")     

def low_student():

    if len(scores)==0:
        print("등록된 학생이 없습니다")
        return
    
    low_score = scores[0]
    low_name = users[0]

    for i in range(1, len(scores)):
        if scores[i]<low_score:
            low_score = scores[i]
            low_name = users[i]
    
    print(f"최저 점수 학생: {low_name}")
    print(f"점수: {low_score}")   


while True:
    print("\n1.학생추가 \n2.저장된 학생 목록 \n3.학생 검색 \n4.학생 삭제 \n5.등록된 학생 평균 구하기 \n6.학생점수 수정 \n7.최고학생 \n8.최저 학생 \n9.종료")
    choice = input("1~9 숫자를 입력하세요: ")
    print("\n")
    
    if choice == "9":
        print("종료합니다")
        break
    
    
    if choice == "1":
            print("학생 추가")
            add_user()
    elif choice =="2":
            print("저장된 학생 목록")
            if len(users)==0:
                 print("등록된 학생이 없습니다")
                 continue
            else:
                 show_users()   
    elif choice == "3":
        print("학생 검색")
        scarch_user()
    elif choice == "4":
        print("학생 삭제")
        del_users()
    elif choice == "5":
        print("등록된 학생의 평균값")
        avg_student()
    elif choice == "6":
        print("수정할 학생")
        update_scores()
    elif choice == "7":
        print("최고 학생")
        best_student()
    elif choice == "8":
        print("최저 학생")
        low_student()