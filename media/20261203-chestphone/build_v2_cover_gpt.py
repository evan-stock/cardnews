"""v2 표지: 사용자가 GPT로 만든 AI 그림(교복 가슴 주머니 폰 2대 + 손 내민 감독 교사) + lay one."""
import sys, shutil; sys.path.insert(0, ".")
from cardnews.render import render
V = "media/20261203-chestphone/v2/"
f = render([{"t": "결국 이번에 현실이 됐다는\n'부정행위 음모론'", "b": "", "lay": "one", "image": V + "cover_bg_gpt.jpg"}], V + "tmpg")
shutil.copy(f[0], V + "cover_gpt.jpg"); shutil.copy(f[0], V + "01.jpg"); shutil.rmtree(V + "tmpg")
