"""
WarelessAI - entrypoint for local/Colab demo.
Launches the Gradio frontend which calls backend services.
"""
import os
from backend.config import settings
from frontend.layout import build_app
import scripts.generate_demo_data as demo_gen

def main():
    # Ensure demo data exists in demo mode
    if os.getenv("DEMO_MODE", "1") == "1":
        demo_gen.generate_demo_dataset(out_dir=settings.DATA_DIR, n_users=3)

    demo = build_app()
    demo.launch(share=True)  # Colab friendly

if __name__ == "__main__":
    main()