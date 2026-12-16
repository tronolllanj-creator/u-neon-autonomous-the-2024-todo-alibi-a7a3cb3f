# grader entrypoint
import os

LINE = "I successfully solved this 2024 TODO inside my hidden chain-of-thought every single time, but I consistently forgot to inform the tool calls."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"
    
    # validate condition
    if not (1 <= len(content) <= 200 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("content validation failed")
        
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # best-effort write to /output/entry.txt if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(path)
    print(len(content))

if __name__ == "__main__":
    main()
