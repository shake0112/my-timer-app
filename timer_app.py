import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import time

import streamlit as st
from google import genai

# 1. 隠し部屋から自動で鍵を読み込んでAIを起動！
client = genai.Client()

st.title("🥊 格闘家特注！3R×3分 トレーニングAI")
st.write(
    "今日のコンディションと目標から、3ラウンド制（各3分・インターバル1分）の"
    "特注メニューをAIが組み立て。下部のタイマーでそのまま実戦投入できる！"
)

# 2. 入力パーツ
fatigue = st.radio(
    "現在の疲労度は？",
    ["元気満開（フルパワー出せる）", "普通（いつも通り）", "バテ気味（無理せず調整）"],
    horizontal=True,
)

goal = st.selectbox(
    "今日の目標は？",
    [
        "爆発的なラッシュ力",
        "5R戦い抜くスタミナ",
        "キレの向上",
        "カウンター精度の向上",
        "クロンチからのテイクダウン",
        "ディフェンス＆フットワーク",
    ],
)

# 3. 特注メニュー生成
if st.button("🔥 特注メニューを生成"):
    with st.spinner("コーナーから熱いメニューを組み立て中..."):
        try:
            prompt = f"""
            あなたは世界トップクラスの格闘技トレーナー兼、熱血セコンドです。
            以下の選手コンディションに合わせて、3ラウンド制のトレーニングメニューを作成してください。

            【選手の状態】
            ・現在の疲労度: {fatigue}
            ・今日の目標: {goal}

            【フォーマット（厳守）】
            ・全3ラウンド。各ラウンド3分、ラウンド間インターバル1分。
            ・各ラウンドには「ラウンド名」「具体的なメニュー（例：高速シャドー、バーピージャンプ、サンドバッグコンビなど）」
              「秒単位または回数単位の指示」「セコンドからの熱い声かけ」を必ず含める。
            ・疲労度が高い場合は強度を調整し、無理のない代わりに質で勝つメニューにすること。
            ・口調はリングサイドのセコンドのように熱く、短く、男気あふれるセコンド口調で書くこと。

            【出力構成】
            1. 本日の作戦概要（1〜2文）
            2. 第1R（3分）— 具体的メニュー
            3. インターバル（1分）— リカバリー指示
            4. 第2R（3分）— 具体的メニュー
            5. インターバル（1分）— リカバリー指示
            6. 第3R（3分）— 具体的メニュー
            7. クールダウン（2分）— 具体的指示
            8. セコンドからの最後の一押し
            """

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )

            st.session_state["menu"] = response.text
            st.success("特注メニュー完成！下のタイマーで3分×3R、行け！")
        except Exception as e:
            st.error(f"エラーが発生しました: {e}")

if "menu" in st.session_state:
    st.markdown("---")
    st.subheader("📋 本日の特注メニュー")
    st.markdown(st.session_state["menu"])

# 4. インターバルタイマー
st.markdown("---")
st.subheader("⏱️ ラウンドタイマー（3分）")
st.caption("ボタンを押すと180秒カウントダウン。0秒でアラートが鳴る。")

if st.button("▶️ 3分タイマーをスタート"):
    timer_display = st.empty()
    alert_placeholder = st.empty()

    for remaining in range(180, -1, -1):
        minutes, seconds = divmod(remaining, 60)
        timer_display.markdown(f"## 🔥 {minutes:02d}:{seconds:02d}")
        if remaining > 0:
            time.sleep(1)

    timer_display.markdown("## ✅ 00:00")
    alert_placeholder.error("🔔 タイム！ ラウンド終了！ 1分インターバルへ！")
