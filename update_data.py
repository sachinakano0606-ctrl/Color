import json
import random

# ブランドのリスト
brands = [
    "UNIQLO", "ZARA", "H&M", "GU", "GAP", "MUJI", "NIKE", "adidas",
    "Gucci", "Prada", "Louis Vuitton", "Dior", "Chanel", "Hermès",
    "Supreme", "Stussy", "BAPE", "Off-White", "Comme des Garçons",
    "Balenciaga", "Burberry", "Ralph Lauren", "Tommy Hilfiger", "Calvin Klein"
]

# 素材のリスト
materials = [
    "コットン", "シルク", "デニム", "ウール", "リネン", "カシミア",
    "ポリエステル", "ナイロン", "レザー", "スエード", "ベルベット",
    "サテン", "ジャージ", "フリース", "シフォン"
]

# スタイルのリスト
styles = [
    "カジュアル", "フォーマル", "ストリート", "スポーツ", "ビジネス",
    "エレガント", "ボヘミアン", "ミニマル", "ヴィンテージ", "モード"
]

# 価格帯のリスト
price_ranges = ["low", "mid", "high"]

# JSONファイルを読み込む
with open('/Users/apple/Desktop/さち合宿用/trend_colors.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 各データに新しいフィールドを追加
for item in data:
    # カテゴリとスタイルの相関
    if item['category'] == 'ビビッド':
        style_weights = [0.3, 0.05, 0.35, 0.15, 0.05, 0.05, 0.02, 0.01, 0.01, 0.01]
    elif item['category'] == 'パステル':
        style_weights = [0.35, 0.1, 0.05, 0.05, 0.05, 0.25, 0.05, 0.05, 0.03, 0.02]
    elif item['category'] == 'アース':
        style_weights = [0.25, 0.15, 0.1, 0.05, 0.2, 0.1, 0.1, 0.02, 0.02, 0.01]
    else:  # ニュートラル
        style_weights = [0.15, 0.25, 0.1, 0.1, 0.25, 0.05, 0.02, 0.05, 0.02, 0.01]

    item['style'] = random.choices(styles, weights=style_weights)[0]

    # スタイルと価格帯の相関
    if item['style'] in ['フォーマル', 'エレガント', 'モード']:
        price_weights = [0.1, 0.3, 0.6]
    elif item['style'] in ['カジュアル', 'ストリート']:
        price_weights = [0.4, 0.4, 0.2]
    else:
        price_weights = [0.2, 0.5, 0.3]

    item['price_range'] = random.choices(price_ranges, weights=price_weights)[0]

    # 価格帯とブランドの相関
    if item['price_range'] == 'low':
        brand_pool = brands[:9]  # UNIQLO, ZARA, H&M, GU, GAP, MUJI, NIKE, adidas, Gucci
    elif item['price_range'] == 'mid':
        brand_pool = brands[6:18]  # NIKE, adidas, Gucci, Prada, Louis Vuitton, Dior, Supreme, Stussy, BAPE, Off-White, Comme des Garçons, Balenciaga
    else:  # high
        brand_pool = brands[8:]  # Gucci, Prada, Louis Vuitton, Dior, Chanel, Hermès, Supreme, Stussy, BAPE, Off-White, Comme des Garçons, Balenciaga, Burberry, Ralph Lauren, Tommy Hilfiger, Calvin Klein

    item['brand'] = random.choice(brand_pool)

    # スタイルと素材の相関
    if item['style'] in ['フォーマル', 'ビジネス', 'エレガント']:
        material_pool = ["シルク", "ウール", "カシミア", "レザー", "サテン", "コットン"]
    elif item['style'] in ['カジュアル', 'ボヘミアン']:
        material_pool = ["コットン", "デニム", "リネン", "ジャージ", "フリース"]
    elif item['style'] == 'ストリート':
        material_pool = ["デニム", "ナイロン", "ポリエステル", "ジャージ", "コットン"]
    elif item['style'] == 'スポーツ':
        material_pool = ["ポリエステル", "ナイロン", "ジャージ", "フリース"]
    else:
        material_pool = materials

    item['material'] = random.choice(material_pool)

# 更新されたデータをJSONファイルに保存
with open('/Users/apple/Desktop/さち合宿用/trend_colors.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# CSVファイルも更新
with open('/Users/apple/Desktop/さち合宿用/trend_colors.csv', 'w', encoding='utf-8-sig') as f:
    # ヘッダー行
    f.write('year,season,color_name,color_code,category,popularity,brand,material,style,price_range\n')

    # データ行
    for item in data:
        f.write(f"{item['year']},{item['season']},{item['color_name']},{item['color_code']},{item['category']},{item['popularity']},{item['brand']},{item['material']},{item['style']},{item['price_range']}\n")

print("データの更新が完了しました！")
print(f"総データ数: {len(data)}件")
