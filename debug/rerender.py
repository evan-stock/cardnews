"""(작업 브랜치 전용 임시) 참고 쇼츠 소리를 내레이션/나머지로 분리: demucs htdemucs two-stems."""
import subprocess, sys, os
d = 'media/20261214-kk-refsep'
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'imageio-ffmpeg', 'demucs', 'soundfile', 'torchaudio', '--extra-index-url', 'https://download.pytorch.org/whl/cpu'], check=True)
import imageio_ffmpeg, shutil
bd = '/tmp/ffbin'; os.makedirs(bd, exist_ok=True); shutil.copy(imageio_ffmpeg.get_ffmpeg_exe(), bd + '/ffmpeg'); os.chmod(bd + '/ffmpeg', 0o755); os.environ['PATH'] = bd + ':' + os.environ['PATH']
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{d}/ref.mp4', '-vn', '-ac', '2', '-ar', '44100', f'{d}/ref.wav'], check=True)
for m in ['htdemucs_ft', 'htdemucs']:
    r = subprocess.run([sys.executable, '-m', 'demucs', '-n', m, '--two-stems=vocals', '--mp3', '-o', f'{d}/sep', f'{d}/ref.wav'])
    if r.returncode == 0: break
for root, _, fs in os.walk(f'{d}/sep'):
    for f in fs:
        p = os.path.join(root, f)
        if p.endswith('.wav'):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-b:a', '256k', p[:-4] + '.mp3'], check=True); os.remove(p)
        print(p)
os.remove(f'{d}/ref.wav')
