#! /home/mars/Coding/Python/DocxToPdf/.venv/bin/python

import ilovepdf
import dotenv
import os
import argparse

dotenv.load_dotenv()

parser = argparse.ArgumentParser(description="Convert DOCX to PDF using iLovePDF API")
parser.add_argument("-r", "--recursive", action="store_true", help="Recursively convert all DOCX files in the input directory")
parser.add_argument("-o", "--output", default="./", help="Path to save the output PDF file")
parser.add_argument("inputs", nargs="+", help="Path to the input DOCX file")
args = parser.parse_args()


def main():
    task = ilovepdf.OfficePdfTask(
        public_key=os.getenv("public_key"),
        secret_key=os.getenv("private_key")
    )
    
    if args.recursive:
        for root, _, files in os.walk(args.inputs[0]):
            for file in files:
                if file.endswith(".docx"):
                    input_path = os.path.join(root, file)
                    task.add_file(input_path)
    else:
        for input_file in args.inputs:
            if input_file.endswith(".docx"):
                task.add_file(input_file)
            else:
                print(f"Skipping non-DOCX file: {input_file}")

    task.execute()
    if not os.path.exists(args.output):
        os.makedirs(args.output)
    task.download(args.output)
    print("Conversion completed successfully!")

if __name__ == "__main__":
    main()
