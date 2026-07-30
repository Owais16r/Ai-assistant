class ImageGenerationService:
    def __init__(self):
        self.model_id = "stabilityai/stable-diffusion-2-1"
        
    def generate_image(self, prompt: str, output_path: str = "output.png"):
        return {"status": "success", "path": output_path, "prompt": prompt}
