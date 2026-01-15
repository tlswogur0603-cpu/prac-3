# 2단계: 반복문과 전역 변수 사용

pokemons = ["피카츄", "라이츄", "파이리", "뮤"] # 데이터 리스트
pokemons = ["피카츄", "라이츄", "파이리", "이상해씨"] # 데이터 리스트
pokemons.append("꼬마돌")

def create_list():
    html_out = "<ul>"

    for name in pokemons:
        html_out = html_out + "<li>" + name + "</li>" # html_out = <ul><li>피카츄</li> 

    html_out = html_out + "</ul>" # html_out = <ul><li>피카츄</li> + </ul>
    return html_out # <ul><li>피카츄</li></ul>

print(create_list) # <ul><li>피카츄</li></ul><ul><li>라이츄</li></ul>
