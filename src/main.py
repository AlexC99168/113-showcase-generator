import os
import shutil
from config import constants
from src.parser import *
from src.assembler import *

def main():
    try:
        projects = parse_submissions_csv(constants.INPUT)

        clips_to_process = []
        
        for project in projects:
            clip = create_clip(project)
            if clip:
                clips_to_process.append((clip, project.name))

        final_clips = []
        
        print("Adding Title Card...")
        final_clips.append(create_title_card())

        print("Adding Text Overlay...")
        final_clips.extend(add_overlay(clips_to_process))

        if final_clips:
            print("Stitching clips together")
            assemble(final_clips)
        else:
            print("No clips found!")

    finally: 
        for item in clips_to_process:
            try:
                item[0].close()
            except:
                pass
            
        if constants.DELETE_TEMP and os.path.exists("data/temp"):
            print("Clearing temp directory")
            shutil.rmtree("data/temp")

if __name__ == "__main__":
    main()