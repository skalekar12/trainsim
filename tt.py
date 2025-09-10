import csv
import datetime
import random

# --- CONFIGURATION ---

OUTPUT_FILENAME = 'timetable.csv'
START_DATETIME = datetime.datetime(2025, 9, 15, 2, 0)  # Monday 2:00 AM
END_DATETIME = datetime.datetime(2025, 9, 16, 1, 30)  # Tuesday 1:30 AM

PEAK_HOURS = [
    (datetime.time(7, 0), datetime.time(11, 0)),
    (datetime.time(17, 0), datetime.time(21, 0))
]

# Platform configuration based on your requirements
# S=Slow, F=Fast, T=Terminus, E=Express
PLATFORM_CONFIG = {
    # Western Railway
    1: {'line': 'WR', 'direction': 'Down', 'type': 'S', 'destinations': ['Bandra', 'Andheri', 'Malad', 'Borivali']},
    3: {'line': 'WR', 'direction': 'Up', 'type': 'S', 'destinations': ['Churchgate']},
    4: {'line': 'WR', 'direction': 'Down', 'type': 'F',
        'destinations': ['Borivali', 'Vasai Road', 'Virar', 'Dahanu Road']},
    5: {'line': 'WR', 'direction': 'Up', 'type': 'F', 'destinations': ['Churchgate']},
    6: {'line': 'WR', 'direction': 'Down', 'type': 'T', 'destinations': ['Borivali', 'Andheri']},
    # Central Railway
    8: {'line': 'CR', 'direction': 'Down', 'type': 'S', 'destinations': ['Kurla', 'Ghatkopar', 'Thane', 'Dombivli']},
    9: {'line': 'CR', 'direction': 'Down', 'type': 'T', 'destinations': ['Thane', 'Dombivli']},
    10: {'line': 'CR', 'direction': 'Up', 'type': 'S', 'destinations': ['CSMT']},
    11: {'line': 'CR', 'direction': 'Down', 'type': 'F',
         'destinations': ['Thane', 'Dombivli', 'Kalyan', 'Titwala', 'Badlapur']},
    12: {'line': 'CR', 'direction': 'Up', 'type': 'F', 'destinations': ['CSMT']},
}

# Sample list of Express/Mail trains with fixed schedules
EXPRESS_TRAINS = [
    {'time': '05:40', 'no': '17617', 'name': 'Tapovan Express', 'dest': 'NED', 'type': 'EXP', 'line': 'CR',
     'dir': 'Down', 'plat': 11, 'halt': 2},
    {'time': '06:15', 'no': '12859', 'name': 'Gitanjali Express', 'dest': 'HWH', 'type': 'EXP', 'line': 'CR',
     'dir': 'Down', 'plat': 11, 'halt': 3},
    {'time': '06:25', 'no': '12124', 'name': 'Deccan Queen', 'dest': 'CSMT', 'type': 'EXP', 'line': 'CR', 'dir': 'Up',
     'plat': 12, 'halt': 2},
    {'time': '06:35', 'no': '22946', 'name': 'Saurashtra Mail', 'dest': 'Okha', 'type': 'EXP', 'line': 'WR',
     'dir': 'Down', 'plat': 4, 'halt': 5},
    {'time': '09:30', 'no': '19015', 'name': 'Saurashtra Express', 'dest': 'PBR', 'type': 'EXP', 'line': 'WR',
     'dir': 'Down', 'plat': 4, 'halt': 2},
    {'time': '12:00', 'no': '12960', 'name': 'Bhuj Dadar Exp', 'dest': 'Dadar (T)', 'type': 'EXP', 'line': 'WR',
     'dir': 'Up', 'plat': 7, 'halt': 15},
    {'time': '14:20', 'no': '50104', 'name': 'Ratnagiri Pass.', 'dest': 'Dadar (T)', 'type': 'EXP', 'line': 'CR',
     'dir': 'Up', 'plat': 14, 'halt': 15},
    {'time': '15:15', 'no': '20907', 'name': 'Sayajinagari Exp', 'dest': 'Bhuj', 'type': 'EXP', 'line': 'WR',
     'dir': 'Down', 'plat': 7, 'halt': 10},
    {'time': '20:35', 'no': '17411', 'name': 'Mahalaxmi Express', 'dest': 'KOP', 'type': 'EXP', 'line': 'CR',
     'dir': 'Down', 'plat': 11, 'halt': 2},
    {'time': '21:30', 'no': '11021', 'name': 'Tirunelveli Exp', 'dest': 'TEN', 'type': 'EXP', 'line': 'CR',
     'dir': 'Down', 'plat': 14, 'halt': 15},
    {'time': '21:40', 'no': '12901', 'name': 'Gujarat Mail', 'dest': 'ADI', 'type': 'EXP', 'line': 'WR', 'dir': 'Down',
     'plat': 7, 'halt': 10},
    {'time': '22:15', 'no': '11058', 'name': 'Amritsar CSMT Exp', 'dest': 'CSMT', 'type': 'EXP', 'line': 'CR',
     'dir': 'Up', 'plat': 12, 'halt': 5},
    {'time': '23:55', 'no': '11041', 'name': 'DR SNSI Exp', 'dest': 'SNSI', 'type': 'EXP', 'line': 'CR', 'dir': 'Down',
     'plat': 13, 'halt': 15},
]


def is_peak(time_obj):
    """Checks if a given time is within peak hours."""
    for start, end in PEAK_HOURS:
        if start <= time_obj <= end:
            return True
    return False


def generate_timetable():
    """Generates the full timetable and writes it to a CSV file."""
    all_trains = []

    # 1. Add fixed Express and Terminating trains
    for train in EXPRESS_TRAINS:
        hour, minute = map(int, train['time'].split(':'))
        train_time = START_DATETIME.replace(hour=hour, minute=minute)
        if train_time >= START_DATETIME and train_time <= END_DATETIME:
            all_trains.append({
                'line': train['line'],
                'direction': train['dir'],
                'time': train_time,
                'train_no': train['no'],
                'train_name': train['name'],
                'destination': train['dest'],
                'type': train['type'],
                'platform': train['plat'],
                'halt_time_min': train['halt']
            })

    # 2. Generate suburban trains for each through platform
    suburban_platforms = [p for p in PLATFORM_CONFIG if PLATFORM_CONFIG[p]['type'] in ['S', 'F']]
    for plat_num in suburban_platforms:
        config = PLATFORM_CONFIG[plat_num]
        current_time = START_DATETIME

        while current_time < END_DATETIME:
            # Determine frequency based on peak/off-peak hours
            if is_peak(current_time.time()):
                interval = random.randint(3, 4)  # Higher frequency during peak
            else:
                interval = random.randint(5, 7)  # Lower frequency off-peak

            # Add a small random element to the next train's departure time
            current_time += datetime.timedelta(minutes=interval, seconds=random.randint(0, 59))

            if current_time >= END_DATETIME:
                break

            # Determine train type (Slow/Fast/AC)
            if config['type'] == 'S':
                train_type = random.choices(['S', 'SF', 'AC'], weights=[85, 12, 3])[0]
            else:  # Fast line
                train_type = random.choices(['F', 'SF', 'AC'], weights=[80, 15, 5])[0]

            # Don't schedule AC locals in the middle of the night
            if not (datetime.time(1, 0) < current_time.time() < datetime.time(4, 0)) or train_type != 'AC':
                all_trains.append({
                    'line': config['line'],
                    'direction': config['direction'],
                    'time': current_time,
                    'train_no': '---',
                    'train_name': f"{random.choice(config['destinations'])} Local",
                    'destination': random.choice(config['destinations']),
                    'type': train_type,
                    'platform': plat_num,
                    'halt_time_min': 1
                })

    # 3. Sort all trains chronologically
    all_trains.sort(key=lambda x: x['time'])

    # 4. Write to CSV file
    with open(OUTPUT_FILENAME, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Line', 'Direction', 'Time', 'Train_No', 'Train_Name', 'Destination', 'Type', 'Platform',
                      'Halt_Time_min']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for train in all_trains:
            writer.writerow({
                'Line': train['line'],
                'Direction': train['direction'],
                'Time': train['time'].strftime('%a %I:%M:%S %p'),  # Format: Mon 08:30:15 AM
                'Train_No': train['train_no'],
                'Train_Name': train['train_name'],
                'Destination': train['destination'],
                'Type': train['type'],
                'Platform': train['platform'],
                'Halt_Time_min': train['halt_time_min']
            })

    print(f"Successfully generated timetable '{OUTPUT_FILENAME}' with {len(all_trains)} train movements.")


if __name__ == '__main__':
    generate_timetable()
