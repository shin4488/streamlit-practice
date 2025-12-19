import streamlit as st
import pandas as pd

st.title("設定テーブル入力")

# 1. 初期データの作成（空のデータフレームまたはデフォルト値）
# カラム名を定義
columns = ["選択肢", "分析日数", "閾値1", "閾値2", "控除1", "控除2", "控除3"]

# 初期データ（例として1行入れていますが、空でもOKです）
default_data = [
    ["USD", 30, 0.5, 1.0, False, False, False]
]
df = pd.DataFrame(default_data, columns=columns)

# 2. カラムの設定 (st.column_configを使用)
column_config = {
    "選択肢": st.column_config.SelectboxColumn(
        "選択肢",
        options=["USD", "JPY", "EUR", "GBP", "AUD"], # 必要に応じて追加
        required=True,
        width="medium"
    ),
    "分析日数": st.column_config.NumberColumn(
        "分析日数",
        min_value=0,
        step=1,
        format="%d", # 整数表示
        help="整数のみ入力可能です"
    ),
    "閾値1": st.column_config.NumberColumn(
        "閾値1",
        step=0.01,
        format="%.2f" # 小数点2桁表示
    ),
    "閾値2": st.column_config.NumberColumn(
        "閾値2",
        step=0.01,
        format="%.2f"
    ),
    "控除1": st.column_config.CheckboxColumn(
        "控除1",
        default=False
    ),
    "控除2": st.column_config.CheckboxColumn(
        "控除2",
        default=False
    ),
    "控除3": st.column_config.CheckboxColumn(
        "控除3",
        default=False
    )
}

# 3. エディタの表示
# num_rows="dynamic" にすると、ユーザーが行を追加・削除できるようになります
edited_df = st.data_editor(
    df,
    column_config=column_config,
    num_rows="dynamic",
    hide_index=True, # インデックス（行番号）を隠す場合
    width="content"
)

st.divider()

# 4. 結果の確認
st.subheader("入力されたデータ")
st.write("以下は編集後のDataFrameです。そのまま計算やDB保存に使用できます。")
st.dataframe(edited_df)

# データ型の確認（デバッグ用）
# st.write(edited_df.dtypes)
