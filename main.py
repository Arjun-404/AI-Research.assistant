from collections.abc import Iterator

import gradio as gr

from app.research_assistant import generate_research_summary

CUSTOM_CSS = """
.app-header {
    text-align: center;
    margin-bottom: 0.75rem;
}
.output-card {
    min-height: 360px;
}
"""

DEFAULT_OUTPUT = "*Your structured research summary will appear here.*"


def research_topic(topic: str) -> Iterator[tuple[str, dict]]:
    """Show a processing state while generating a structured research summary."""
    cleaned = (topic or "").strip()
    if not cleaned:
        yield (
            "⚠️ Please enter a topic to research.",
            gr.update(value="Research Topic", interactive=True),
        )
        return

    yield (
        f"⏳ **Processing...** Researching **{cleaned}**...",
        gr.update(value="⏳ Processing...", interactive=False),
    )

    try:
        summary = generate_research_summary(cleaned)
    except Exception as exc:
        summary = f"❌ **Error generating summary:** `{exc}`"

    yield summary, gr.update(value="Research Topic", interactive=True)


def clear_fields() -> tuple[str, str]:
    """Reset the topic input and research summary output."""
    return "", DEFAULT_OUTPUT


with gr.Blocks(title="AI Research Assistant") as demo:
    gr.Markdown(
        "# AI Research Assistant\n"
        "Enter any topic and get a beginner-friendly, research summary.",
        elem_classes=["app-header"],
    )

    with gr.Row(equal_height=False):
        with gr.Column(scale=1):
            topic_input = gr.Textbox(
                label="Topic",
                placeholder="Example: What is an AI Agent?",
                lines=3,
                autofocus=True,
            )
            with gr.Row():
                clear_btn = gr.Button("Clear", variant="secondary")
                submit_btn = gr.Button("Research Topic", variant="primary")

            gr.Examples(
                examples=[
                    ["What is an AI Agent?"],
                    ["How do Large Language Models work?"],
                    ["FIFA World Cup 2026"],
                ],
                inputs=topic_input,
                label="Try an example",
            )

        with gr.Column(scale=2):
            output_md = gr.Markdown(
                value=DEFAULT_OUTPUT,
                label="Research Summary",
                show_label=True,
                container=True,
                padding=True,
                line_breaks=True,
                buttons=["copy"],
                elem_classes=["output-card"],
            )

    submit_btn.click(
        fn=research_topic,
        inputs=topic_input,
        outputs=[output_md, submit_btn],
    )
    topic_input.submit(
        fn=research_topic,
        inputs=topic_input,
        outputs=[output_md, submit_btn],
    )
    clear_btn.click(
        fn=clear_fields,
        inputs=None,
        outputs=[topic_input, output_md],
    )


if __name__ == "__main__":
    demo.launch(theme=gr.themes.Ocean(), css=CUSTOM_CSS)
