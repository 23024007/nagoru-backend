import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from geopy.distance import geodesic

app = Flask(__name__)
# フロントエンドからのクロスドメイン通信を全許可
CORS(app)

# 名護市内の全スポットの座標データ（ナゴるデータベース）
SPOTS = {
    "meio": {"lat": 26.6025, "lon": 127.9821, "name": "名桜大学"},
    "pineapple_park": {"lat": 26.6322, "lon": 127.9678, "name": "ナゴパイナップルパーク"},
    "nago_agri_park": {"lat": 26.6290, "lon": 127.9650, "name": "なごアグリパーク"},
    "gabusoka_soba": {"lat": 26.6180, "lon": 127.9780, "name": "我部祖河食堂 名護"},
    "asahis_restaurant": {"lat": 26.5980, "lon": 127.9750, "name": "朝日レストラン"},
    "park_21st": {"lat": 26.5912, "lon": 127.9735, "name": "21世紀の森公園"},
    "captain_kangaroo": {"lat": 26.6200, "lon": 127.9400, "name": "キャプテンカンガルー"},
    "miyazato_soba": {"lat": 26.5965, "lon": 127.9710, "name": "宮里そば"},
    "nago_port": {"lat": 26.5875, "lon": 127.9730, "name": "名護漁港食堂"},
    "yukino": {"lat": 26.5910, "lon": 127.9780, "name": "ゆきの"},
    "ganaha_yakiniku": {"lat": 26.5925, "lon": 127.9790, "name": "我那覇焼肉店"},
    "higashi_shokudo": {"lat": 26.5890, "lon": 127.9820, "name": "ひがし食堂"},
    "neopark": {"lat": 26.6001, "lon": 127.9902, "name": "ネオパークオキナワ"},
    "aeon_namco": {"lat": 26.5970, "lon": 127.9940, "name": "モーリーファンタジー名護店"},
    "nago_central_park": {"lat": 26.5930, "lon": 127.9880, "name": "名護中央公園"},
    "manmi": {"lat": 26.6120, "lon": 127.9950, "name": "島豚七輪焼 満味"},
    "shokudo_shurei": {"lat": 26.6150, "lon": 128.0050, "name": "食堂 守礼"}
}

@app.route('/')
def home():
    return jsonify({"status": "オンライン", "message": "名護RPG バックエンド稼働中！"})

@app.route('/api/checkin', methods=['POST'])
def checkin():
    data = request.json or {}
    spot_id = data.get('spot_id')
    user_lat = data.get('lat')
    user_lon = data.get('lon')

    if spot_id not in SPOTS:
        return jsonify({"success": False, "message": "存在しないスポットです"}), 400

    if user_lat is None or user_lon is None:
        return jsonify({"success": False, "message": "位置情報が取得できませんでした"}), 400

    target = SPOTS[spot_id]
    target_coords = (target['lat'], target['lon'])
    user_coords = (user_lat, user_lon)

    # 距離（メートル）を計算
    distance = geodesic(target_coords, user_coords).meters

    # 100m以内にいれば判定OK
    if distance <= 100:
        return jsonify({
            "success": True,
            "message": f"【{target['name']}】への現地チェックイン成功！限定ボーナスを獲得しました！",
            "distance": round(distance, 1)
        })
    else:
        return jsonify({
            "success": False,
            "message": f"スポットから離れています（現在地から約{int(distance)}m）",
            "distance": round(distance, 1)
        })

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)