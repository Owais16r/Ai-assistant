import uvicorn
import os
import subprocess
if __name__ == "__main__":
    print("Starting HYBRID_AI Ultimate Universal Assistant Server...")
    os.makedirs("chroma_db", exist_ok=True)
    os.makedirs("uploads", exist_ok=True)
    subprocess.Popen(
    ["npm", "run", "dev"],
    cwd=os.path.join(os.getcwd(), "frontend"),
    shell=True
)
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
