"""介面：Gradio 畫面。這一層不寫 SQL、不呼叫 Groq、不放商業規則。"""
import gradio as gr

import ai_parser
import service
from config import ALL_CATEGORIES, CATEGORIES, DB_PATH


def build_demo(db_path, ask_fn):
    with gr.Blocks(title="AI 二手教科書交換平台") as demo:
        gr.Markdown("# AI 二手教科書交換平台")
        gr.Markdown("使用說明：在「刊登二手書」用一句話描述要賣的書；在「查詢」選類別找書；在「標記已售出」輸入刊登編號。")

        with gr.Tab("刊登二手書"):
            desc = gr.Textbox(label="用一句話描述你要賣的書", placeholder="例如：微積分課本八成新，賣 300 元")
            post_btn = gr.Button("刊登")
            post_msg = gr.Textbox(label="結果", interactive=False)
            post_btn.click(lambda d: service.post_listing(db_path, d, ask_fn), desc, post_msg)

        with gr.Tab("查詢"):
            cat = gr.Dropdown([ALL_CATEGORIES] + CATEGORIES, value=ALL_CATEGORIES, label="類別")
            search_btn = gr.Button("查詢")
            table = gr.Dataframe(headers=["編號", "書名", "類別", "書況", "價格"], interactive=False)
            search_msg = gr.Textbox(label="訊息", interactive=False)
            search_btn.click(lambda c: service.search(db_path, c), cat, [table, search_msg])

        with gr.Tab("標記已售出"):
            num = gr.Number(label="刊登編號", precision=0)
            sold_btn = gr.Button("標記已售出")
            sold_msg = gr.Textbox(label="結果", interactive=False)
            sold_btn.click(lambda n: service.mark_sold(db_path, n), num, sold_msg)

    return demo


if __name__ == "__main__":
    service.setup(DB_PATH)
    build_demo(DB_PATH, ai_parser.make_ask()).launch()
