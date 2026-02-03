import streamlit as st
import qrcode
from io import BytesIO

# 画面のタイトル
st.title("なんでも QRメーカー")

# 説明文
st.write("文字でもURLでもQRにできます")

# 入力欄
target_text = st.text_input("QRコードにしたい文字やURLを入力してね👇", "")

if target_text:
    # QRコードを作成
    img = qrcode.make(target_text)
    
    # 画像を表示するためにバイナリデータに変換するっち
    buf = BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()
    
    # 画面にQRコードを表示
    st.image(byte_im, caption="できた！長押しで保存してね")
    
    # ダウンロードボタンも設置しちゃうっち
    st.download_button(
        label="QRコードをダウンロードする",
        data=byte_im,
        file_name="my_qrcode.png",
        mime="image/png"
    )

# st.write("---")
# st.caption("Created by 主さん & Gemini-chi 🍄")
