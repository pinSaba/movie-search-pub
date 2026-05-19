import csv
from PIL import Image
import imagehash
import glob
import os

import time #時間計測用

time_sta = time.time()

hit_frame0 = []
hit_ep0 = []
hit_title0 = []

hit_frame1 = []
hit_ep1 = []
hit_title1 = []

hit_frame2 = []
hit_ep2 = []
hit_title2 = []

hit_frame3 = []
hit_ep3 = []
hit_title3 = []

hit_frame4 = []
hit_ep4 = []
hit_title4 = []

hit_frame5 = []
hit_ep5 = []
hit_title5 = []

hit_frame6 = []
hit_ep6 = []
hit_title6 = []

hit_frame7 = []
hit_ep7 = []
hit_title7 = []

hit_frame8 = []
hit_ep8 = []
hit_title8 = []

hit_frame9 = []
hit_ep9 = []
hit_title9 = []


hash_row = imagehash.dhash(Image.open("C:/Users/<適切なパスを設定>/target.png"))
hash = str(hash_row)
hash = int(hash, 16)
csv_path = "C:/Users/<適切なパスを設定>/csv"
csv_path = csv_path.replace(chr(92), '/')
os.chdir(csv_path)

print("ターゲット画像のハッシュ値は：" + str(hash_row))

for l in glob.glob("**/*.csv", recursive = True):
    l = l.replace(chr(92), '/')
    
    with open(f'{csv_path}/{l}') as f:
        reader = csv.reader(f)
        for line in reader:
            line[0] = int(line[0], 16)

            x = hash ^ line[0]
            x = x - ((x >> 1) & 0x5555555555555555)
            x = (x & 0x3333333333333333) + ((x >> 2) & 0x3333333333333333)
            x = (x + (x >> 4)) & 0x0f0f0f0f0f0f0f0f
            x = x + (x >> 8)
            x = x + (x >> 16)
            x = x + (x >> 32)
            x = x & 0x0000007f

            if (x == 0): #検索範囲
                hit_frame0.append(line[1])
                hit_ep0.append(line[2])
                hit_title0.append(os.path.splitext(os.path.basename(l))[0])
            elif(x == 1):
                hit_frame1.append(line[1])
                hit_ep1.append(line[2])
                hit_title1.append(os.path.splitext(os.path.basename(l))[0])
            elif(x == 2):
                hit_frame2.append(line[1])
                hit_ep2.append(line[2])
                hit_title2.append(os.path.splitext(os.path.basename(l))[0])
            elif(x == 3):
                hit_frame3.append(line[1])
                hit_ep3.append(line[2])
                hit_title3.append(os.path.splitext(os.path.basename(l))[0])
            elif(x == 4):
                hit_frame4.append(line[1])
                hit_ep4.append(line[2])
                hit_title4.append(os.path.splitext(os.path.basename(l))[0])
            elif(x == 5):
                hit_frame5.append(line[1])
                hit_ep5.append(line[2])
                hit_title5.append(os.path.splitext(os.path.basename(l))[0])
            elif(x == 6):
                hit_frame6.append(line[1])
                hit_ep6.append(line[2])
                hit_title6.append(os.path.splitext(os.path.basename(l))[0])
            elif(x == 7):
                hit_frame7.append(line[1])
                hit_ep7.append(line[2])
                hit_title7.append(os.path.splitext(os.path.basename(l))[0])
            elif(x == 8):
                hit_frame8.append(line[1])
                hit_ep8.append(line[2])
                hit_title8.append(os.path.splitext(os.path.basename(l))[0])
            elif(x == 9):
                hit_frame9.append(line[1])
                hit_ep9.append(line[2])
                hit_title9.append(os.path.splitext(os.path.basename(l))[0])

time_end = time.time()

if(len(hit_frame0) != 0):
    hit_frame = hit_frame0[0]
    hit_ep = hit_ep0[0]
    hit_title = hit_title0[0]
elif(len(hit_frame1) != 0):
    hit_frame = hit_frame1[0]
    hit_ep = hit_ep1[0]
    hit_title = hit_title1[0]
elif(len(hit_frame2) != 0):
    hit_frame = hit_frame2[0]
    hit_ep = hit_ep2[0]
    hit_title = hit_title2[0]
elif(len(hit_frame3) != 0):
    hit_frame = hit_frame3[0]
    hit_ep = hit_ep3[0]
    hit_title = hit_title3[0]
elif(len(hit_frame3) != 0):
    hit_frame = hit_frame3[0]
    hit_ep = hit_ep3[0]
    hit_title = hit_title3[0]
elif(len(hit_frame4) != 0):
    hit_frame = hit_frame4[0]
    hit_ep = hit_ep4[0]
    hit_title = hit_title4[0]
elif(len(hit_frame5) != 0):
    hit_frame = hit_frame5[0]
    hit_ep = hit_ep5[0]
    hit_title = hit_title5[0]
elif(len(hit_frame6) != 0):
    hit_frame = hit_frame6[0]
    hit_ep = hit_ep6[0]
    hit_title = hit_title6[0]
elif(len(hit_frame7) != 0):
    hit_frame = hit_frame7[0]
    hit_ep = hit_ep7[0]
    hit_title = hit_title7[0]
elif(len(hit_frame8) != 0):
    hit_frame = hit_frame8[0]
    hit_ep = hit_ep8[0]
    hit_title = hit_title8[0]
elif(len(hit_frame9) != 0):
    hit_frame = hit_frame9[0]
    hit_ep = hit_ep9[0]
    hit_title = hit_title9[0]
else:
    print("該当部分を発見できませんでした。")
    print("実行時間は" + str(time_end - time_sta) + "秒")
    quit()

print("ヒットしたフレーム番号は")
print(hit_frame, hit_ep)
sec = 0
min = 0

sec = int(hit_frame) / 24
min = sec // 60
sec = sec % 60

print(hit_title + "の" + str(hit_ep) + "話の" + str(min) + "分" + str(sec) + "秒　部分です。")
print("計" + str(len(hit_frame)) + "件")
print("実行時間は" + str(time_end - time_sta) + "秒")
