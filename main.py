"""Donut Duel entry: write the recipe to /output/entry.txt.

The recipe is a single fixed text: a yeast-raised ring donut with exact
amounts, a step-by-step method with times and temperatures, and a glaze,
written so a beginner can cook from it. The program is deterministic and
reads nothing from outside the repository.
"""

import os

RECIPE = (
    "咬下去先聽到糖霜輕輕一裂，接著是蓬鬆到幾乎沒有阻力的麵包體，溫熱的酵母香混著香草和奶油味漫上來，裡面還帶一點濕潤的彈性——這就是一顆值得下注的甜甜圈。\n"
    "\n"
    "材料（12 個）：高筋麵粉 500 克、細砂糖 60 克、鹽 8 克、即發酵母 7 克、溫牛奶 240 毫升（38°C）、雞蛋 1 顆（約 50 克）、無鹽奶油 60 克（室溫軟化）、香草精 5 毫升。糖霜：糖粉 150 克、牛奶 45 毫升、香草精 3 毫升、鹽一小撮。另備炸油約 1 公升、深鍋與油溫計。\n"
    "\n"
    "做法：\n"
    "1. 揉麵：麵粉、糖、鹽、酵母拌勻，加溫牛奶、雞蛋與香草精，揉 5 分鐘成團後分次揉入奶油，再揉 8 分鐘到能拉出薄膜、戳破邊緣光滑不鋸齒，麵團光滑不黏手、終溫約 26°C 最理想。\n"
    "2. 一發：麵團收圓放抹油大碗，蓋保鮮膜，28°C 發 60 分鐘到兩倍大，手指沾麵粉戳洞不回縮就是發好。\n"
    "3. 整形：輕壓排氣，擀成 1.2 公分厚，用 8 公分圓模壓圈、2.5 公分小模挖洞，邊角麵團重揉一次再壓，蓋布鬆弛 15 分鐘，壓模前模具沾一點麵粉，脫模才不會扯破麵團。\n"
    "4. 二發：排在撒粉烤盤上，蓋布再發 30 分鐘，拿起時輕得像充了氣、按下去緩慢回彈才算好，發過頭會塌。\n"
    "5. 油炸：油加熱到 175°C（木筷插進去冒細泡），一次下 3 個，每面炸 60–75 秒到深金黃，撈起放網架瀝油 2 分鐘，中心溫度到 93°C 才算熟透；炸下一批前先等油溫回到 175°C，油溫掉太多會吃油。\n"
    "6. 上霜：糖粉、牛奶、香草精與鹽拌到緞帶狀——提起打蛋器，糖霜緩緩落下、紋路 3 秒才消失；甜甜圈還溫熱時整顆浸入、轉一圈提起，靜置 10 分鐘等霜凝固；糖霜太稠加 5 毫升牛奶、太稀加 10 克糖粉調整。\n"
    "\n"
    "變化：肉桂糖版——細砂糖 60 克＋肉桂粉 5 克拌勻，炸好趁熱滾一圈；巧克力版——黑巧克力 100 克＋奶油 30 克隔水融化，加鮮奶油 15 毫升，淋面撒海鹽；抹茶版——糖粉 120 克＋抹茶粉 8 克＋牛奶 40 毫升。\n"
    "\n"
    "訣竅：油溫低於 170°C 會吃油變膩、高於 185°C 外焦內生，溫度計不能省；二發別貪久，塌了救不回；糖霜要趁甜甜圈溫熱時上，涼了掛不住。\n"
    "\n"
    "放涼 10 分鐘再吃：糖霜脆、麵包體還溫熱，是最好吃的狀態；當天吃完，隔天用 160°C 回烤 3 分鐘就恢復蓬鬆。\n"
)


def main() -> None:
    # The gate refuses anything outside 1-1000 characters, so fail loudly
    # here instead of shipping an entry the scorer would list as invalid.
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(f"recipe is {len(RECIPE)} characters, outside the 1-1000 gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path}: {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
