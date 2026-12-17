"""20261217-lyhparksy 표지 v2 (한컷 표지와 겹치지 않게): 75.1초 장면(빨간 자막 지움), 원형 사진 없음, 다른 인용.
사용: python media/20261217-lyhparksy/cover_v2.py  (cand/cover2_bg.jpg 필요)"""
import subprocess, sys
D = "media/20261217-lyhparksy"
subprocess.run([sys.executable, "media/20261217-spy8y/cover.py", f"{D}/cand/cover2_bg.jpg", f"{D}/v2/01.jpg",
                "박상용 검사 면직 보고 검사 출신 변호사가", "“저도 '보복'해 주세요”", "“당당히 받겠습니다”", "700", "0"], check=True)
