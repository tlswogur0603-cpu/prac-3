# 1단계: 직접 문자열 더하기
# 데이터: 피카츄, 라이츄, 파이리
# 목표: <ul><li>피카츄</li><li>라이츄</li><li>파이리</li></ul>


start_ul = "<ul>"
end_ul = "</ul>"
start_li = "<li>"
end_li = "</li>"

result = start_ul + start_li + "피카츄" + end_li + start_li + "라이츄" + end_li + start_li + "파이리" + end_li + end_ul

print(result)