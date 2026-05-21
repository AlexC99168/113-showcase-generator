import os
import yt_dlp
import gdown
from config import constants
from moviepy import *
from moviepy.audio.fx import AudioFadeOut

def create_title_card(width=1920, height=1080, duration=3):
    bg = ColorClip(size=(width, height), color=(255, 255, 255)).with_duration(duration)
    icon = ImageClip(constants.ICON).with_duration(duration).resized(height=380)
    
    full_text = f"{constants.TITLE_TEXT}\n{constants.SUBTITLE_TEXT}"
    
    combined_txt = TextClip(
        text=full_text,
        font_size=150, 
        color=constants.PINK113, 
        font=constants.FONT, 
        method='label',
        text_align='left', 
        size=(None, 450)   
    )

    gap = 70
    total_w = icon.w + gap + combined_txt.w
    start_x = (width - total_w) // 2
    text_x = start_x + icon.w + gap
    
    icon_y = (height - icon.h) // 2
    text_y = (height - combined_txt.h) // 2 - 20

    icon_clip = icon.with_position((start_x, icon_y))
    txt_clip = combined_txt.with_duration(duration).with_position((text_x, text_y))

    return CompositeVideoClip([bg, icon_clip, txt_clip])

def handle_manual(output_path, project_name):
    print(f"\nACTION REQUIRED for: '{project_name}'")
    print(f"Expected destination file: {output_path}")
    print("Please manually download the video and place it at the path above.")

    while True:
        user_input = input("Have you added the file to the temp folder? (y/n): ").strip().lower()

        if user_input == "y":
            if os.path.exists(output_path):
                print(f"Found the manual file for '{project_name}'. Continuing!")
                return output_path
            else:
                print(f"Verification Failed, cannot find file at: {output_path}")
                print("Please check the folder path and file extension, then try again.")
        
        elif user_input == 'n':
            print(f"Skipping project '{project_name}'.\n")
            return None
        
        else:
            print("Invalid input. Please enter 'y' or 'n' to skip.")

def download_raw(project):
    os.makedirs("data/temp", exist_ok=True)
    output_path = f"data/temp/{project.name}.mp4"

    if os.path.exists(output_path):
        return output_path
    
    print(f"Downloading video for: {project.name}...")

    if "youtu" in project.url:
        ydl_opts = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'outtmpl': output_path,
            'quiet': True,
            'js_runtimes': {'node': {}},
            'remote_components': ['ejs:github'],
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            try: 
                ydl.download([project.url])
            except: 
                print(f"Youtube Failure on {project.name}")
                return handle_manual(output_path, project.name)

    elif "drive.google" in project.url:
        try:
            file_id = project.url.split("/file/d/")[1].split("/")[0]
            download_url = f"https://drive.google.com/uc?id={file_id}"
            gdown.download(download_url, output_path, quiet=True)
        except:
            print(f"Could not download {project.name}")
            return handle_manual(output_path, project.name) 
   
    else:
        print(f"Unknown URL format for {project.name}")
        return handle_manual(output_path, project.name)
    
    return output_path

def create_clip(project):
    raw_video_path = download_raw(project)

    if not raw_video_path or not os.path.exists(raw_video_path):
        return None
    
    full_clip = VideoFileClip(raw_video_path, audio=False)

    start = project.start_seconds()
    end = project.end_seconds()

    print(f"Trimming '{project.name}' from {start}s to {end}s")

    trimmed_clip = full_clip.subclipped(start, end)

    return trimmed_clip

# Takes in a list of tuples: [(moviepy_clip, project_name),...]
def add_overlay(clips_with_names):
    TARGET_W, TARGET_H = 1920, 1080
    BOTTOM_MARGIN = 180

    final_clips = []

    for raw_clip, project_name in clips_with_names:
        clip = raw_clip.resized(height=TARGET_H)

        if clip.w != TARGET_W:
            clip = CompositeVideoClip(
                [ColorClip(size=(TARGET_W, TARGET_H), color=(0,0,0)), clip.with_position("center")], 
                size=(TARGET_W, TARGET_H)
            )
        
        clip = clip.with_duration(raw_clip.duration)

        txt_clip = TextClip(
            text=project_name,
            font_size=90,
            color='white',
            font=constants.FONT, 
            size=(None, 150),
            text_align='left'
        )

        icon_h = 110
        icon_img = ImageClip(constants.ICON).with_duration(clip.duration).resized(height=icon_h)

        padding = 40
        gap = 20
        bar_w = padding + icon_img.w + gap + txt_clip.w + padding
        bar_h = 160

        # Background bar
        bg_bar = ColorClip(size=(int(bar_w), bar_h), color=(0, 0, 0))
        bar_y = TARGET_H - BOTTOM_MARGIN - bar_h
        bg_bar = bg_bar.with_opacity(0.85).with_duration(clip.duration).with_position((0, bar_y))
        
        # Pink accent line
        accent_h = 8
        pink_line = ColorClip(size=(int(bar_w), accent_h), color=constants.PINK113)
        pink_line = pink_line.with_duration(clip.duration).with_position((0, bar_y + bar_h - accent_h))
        
        # Alignment Math
        icon_y = bar_y + (bar_h - icon_img.h) // 2
        icon_center_y = icon_y + (icon_img.h // 2)
        icon_placed = icon_img.with_position((padding, icon_y))

        txt_y = icon_center_y - (txt_clip.h // 2) - 12
        txt_placed = txt_clip.with_duration(clip.duration).with_position((padding + icon_img.w + gap, txt_y))

        # Combine everything
        clip_with_overlay = CompositeVideoClip([clip, bg_bar, pink_line, icon_placed, txt_placed])
        final_clips.append(clip_with_overlay)

    return final_clips

def assemble(final_clips):
    final_video = concatenate_videoclips(final_clips, method="compose")
        
    bg_music = AudioFileClip(constants.BGM)
    bg_music = bg_music.with_duration(final_video.duration)
    final_video = final_video.with_audio(bg_music)
    final_video = AudioFadeOut(2).apply(final_video)

    final_video.write_videofile(
        constants.OUTPUT,
        fps=constants.FPS,
        codec="libx264",
        audio_codec="aac"
    )

    final_video.close()
    bg_music.close()

    for clip in final_clips:
        clip.close()