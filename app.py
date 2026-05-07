import streamlit as st

st.set_page_config(page_title="Cisco操作ガイド", layout="centered")

st.markdown("""
<style>
.stHeader { color: #005A9C !important; }
.cmd-box { background-color: #1e1e1e; color: #00ff00; padding: 15px; border-radius: 5px; font-family: 'Courier New', Courier, monospace; margin: 10px 0; }
.step-title { font-weight: bold; color: #005A9C; border-bottom: 2px solid #005A9C; margin-top: 20px; }
.credit { text-align: right; font-size: 12px; color: #666; }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="credit">開発/制作：緒方</p>', unsafe_allow_html=True)
st.title("💻 Ciscoルータ基本操作ガイド")

tab1, tab2, tab3 = st.tabs(["🔑 ログイン・モード切替", "📝 基本コマンド集", "💾 保存・再起動"])

with tab1:
    st.markdown('<div class="step-title">1. コンソール接続</div>', unsafe_allow_html=True)
    st.write("PCとルータをロールオーバーケーブルで接続し、Tera Term等で接続します。")
    st.info("設定：9600bps / 8bit / パリティなし / ストップビット1 / フロー制御なし")

    st.markdown('<div class="step-title">2. ユーザー実行モード (参照のみ)</div>', unsafe_allow_html=True)
    st.markdown('<div class="cmd-box">Router></div>', unsafe_allow_html=True)

    st.markdown('<div class="step-title">3. 特権実行モード (管理操作)</div>', unsafe_allow_html=True)
    st.write("設定確認や保存ができるモードに昇格します。")
    st.markdown('<div class="cmd-box">Router> enable<br>Router#</div>', unsafe_allow_html=True)

    st.markdown('<div class="step-title">4. グローバルコンフィグモード (設定変更)</div>', unsafe_allow_html=True)
    st.write("IPアドレスの設定など、中身を書き換える時に使います。")
    st.markdown('<div class="cmd-box">Router# configure terminal<br>Router(config)#</div>', unsafe_allow_html=True)

with tab2:
    st.subheader("📋 現場でよく使うコマンド")
    
    category = st.selectbox("カテゴリ選択", ["確認系", "IP設定", "ステータス"])
    
    if category == "確認系":
        st.write("**現在の設定を表示**")
        st.markdown('<div class="cmd-box">show running-config</div>', unsafe_allow_html=True)
        st.write("**保存されている設定を表示**")
        st.markdown('<div class="cmd-box">show startup-config</div>', unsafe_allow_html=True)
        st.write("**バージョン・稼働時間の確認**")
        st.markdown('<div class="cmd-box">show version</div>', unsafe_allow_html=True)

    elif category == "IP設定":
        st.write("**インターフェースへIP付与**")
        st.markdown('<div class="cmd-box">interface GigabitEthernet0/0<br>ip address 192.168.1.1 255.255.255.0<br>no shutdown</div>', unsafe_allow_html=True)
        st.write("**デフォルトゲートウェイ設定**")
        st.markdown('<div class="cmd-box">ip route 0.0.0.0 0.0.0.0 192.168.1.254</div>', unsafe_allow_html=True)

    elif category == "ステータス":
        st.write("**ポートの死活監視・IP一覧**")
        st.markdown('<div class="cmd-box">show ip interface brief</div>', unsafe_allow_html=True)
        st.write("**ルーティングテーブルの確認**")
        st.markdown('<div class="cmd-box">show ip route</div>', unsafe_allow_html=True)

with tab3:
    st.warning("⚠️ Ciscoは設定しただけでは保存されません！電源を切ると消えます。")
    
    st.markdown('<div class="step-title">設定の保存 (特権モードで実行)</div>', unsafe_allow_html=True)
    st.markdown('<div class="cmd-box">copy running-config startup-config</div>', unsafe_allow_html=True)
    st.write("※ `write memory` (wr) でも可")

    st.markdown('<div class="step-title">ルータの再起動</div>', unsafe_allow_html=True)
    st.markdown('<div class="cmd-box">reload</div>', unsafe_allow_html=True)

    st.markdown('<div class="step-title">設定の全消去 (初期化)</div>', unsafe_allow_html=True)
    st.markdown('<div class="cmd-box">erase startup-config</div>', unsafe_allow_html=True)

st.markdown("---")
st.info("💡 **ヒント**: コマンドは途中まで打って `Tab` キーを押すと補完されます。また、`?` を打つと次に打てる候補が出てきます。")
