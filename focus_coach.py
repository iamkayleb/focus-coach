import argparse
from dataclasses import asdict
from datetime import datetime
from coach import CoachClient
import os
from pathlib import Path
import sys
from session_logger import Session, load_sessions, save_sessions
from dotenv import load_dotenv
load_dotenv()

coach = CoachClient()
api_key = os.environ.get('ANTHROPIC_API_KEY')
if not api_key:
   print("ANTHROPIC_API_KEY not found. Did you set up your .env file?")
   sys.exit(1)


def start_session():
    # TODO: capture coach response so we can log it alongside the session
    task = input('What are you working on?')
    print()
    try:
        for coach in coach.respond(task):
            print(coach, end="", flush=True)
        print('\n')
    except anthropic.APIError as e:
        print(f'Sorry, I\'m having trouble connecting. Try again in a moment.')
        return
    new_session = Session(task_description=task)
    sessions = load_sessions('sessions.json')
    sessions.append(asdict(new_session))
    save_sessions(sessions, 'sessions.json')
    
    print('Session started. Run `python focus_coach.py end` when done')
def end_session():
    sessions = load_sessions('sessions.json')
    if not sessions:
        print('No sessions found. Run "python focus_coach.py start" to begin one.')
        return
    current_session = sessions[-1]

    if current_session.get('ended_at'):
        print('The last session has already been ended. Start a new one with `start`.')
        return
    feedback = input('How did the session go?')

    current_session['ended_at'] = datetime.now().isoformat()
    current_session['notes'] = feedback

    save_sessions(sessions, 'sessions.json')
    print('Session logged. Nice work.')

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Focus coach - AI companion for focus")
    subparsers = parser.add_subparsers(dest='command', required=True)
    subparsers.add_parser('start', help='Start a focus session ')
    subparsers.add_parser('end', help="End the current session ")

    args = parser.parse_args()

    if args.command == 'start':
        start_session()
    elif args.command == 'end':
            end_session()
            