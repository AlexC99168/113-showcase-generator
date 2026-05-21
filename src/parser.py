import csv
from config import constants

class ProjectVideo:
    def __init__(self, name, url, start, end):
        self.name = name
        self.url = url
        self.start = start
        self.end = end

    def __repr__(self):
        return self.name
    
    def start_seconds(self):
        minutes, seconds = map(int, self.start.split(':'))
        return (minutes * 60) + seconds
    
    def end_seconds(self):
        minutes, seconds = map(int, self.end.split(':'))
        return (minutes * 60) + seconds

def parse_submissions_csv(file_path):
    video_projects = []
    
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            project = ProjectVideo(
                name=row['Project Name'],
                url=row['Video Link'],
                start=row['Start Time (MM:SS)'],
                end=row['End Time (MM:SS)']
            )
            video_projects.append(project)
    
    return video_projects