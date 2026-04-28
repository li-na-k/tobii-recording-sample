import tobii_research as tr
import csv
import time

eyetrackers = tr.find_all_eyetrackers()
if not eyetrackers:
    print("No eye tracker was found.")
    exit()

eyetracker = eyetrackers[0]

f = open("tobii_raw_data.csv", "w", newline="", encoding='utf-8-sig')
writer = csv.writer(f, delimiter=';')

writer.writerow([
    "device_timestamp", # in ms
    "system_timestamp",

    "left_gaze_x_display", "left_gaze_y_display",
    "right_gaze_x_display", "right_gaze_y_display",

    "left_gaze_x_user", "left_gaze_y_user", "left_gaze_z_user", 
    "right_gaze_x_user", "right_gaze_y_user", "right_gaze_z_user",

    "left_gaze_origin_x", "left_gaze_origin_y", "left_gaze_origin_z",
    "right_gaze_origin_x", "right_gaze_origin_y", "right_gaze_origin_z",

    "left_pupil_diameter_mm",
    "right_pupil_diameter_mm",

    "left_gaze_validity",
    "right_gaze_validity",
    "left_pupil_validity",
    "right_pupil_validity",
    "left_gaze_origin_validity",
    "right_gaze_origin_validity"
])

def gaze_callback(gaze_data):
    writer.writerow([

        gaze_data["device_time_stamp"],
        gaze_data["system_time_stamp"],

        gaze_data["left_gaze_point_on_display_area"][0],
        gaze_data["left_gaze_point_on_display_area"][1],

        gaze_data["right_gaze_point_on_display_area"][0],
        gaze_data["right_gaze_point_on_display_area"][1],

        gaze_data["left_gaze_point_in_user_coordinate_system"][0],
        gaze_data["left_gaze_point_in_user_coordinate_system"][1],
        gaze_data["left_gaze_point_in_user_coordinate_system"][2],

        gaze_data["right_gaze_point_in_user_coordinate_system"][0],
        gaze_data["right_gaze_point_in_user_coordinate_system"][1],
        gaze_data["right_gaze_point_in_user_coordinate_system"][2],

        gaze_data["left_gaze_origin_in_user_coordinate_system"][0],
        gaze_data["left_gaze_origin_in_user_coordinate_system"][1],
        gaze_data["left_gaze_origin_in_user_coordinate_system"][2],

        gaze_data["right_gaze_origin_in_user_coordinate_system"][0],
        gaze_data["right_gaze_origin_in_user_coordinate_system"][1],
        gaze_data["right_gaze_origin_in_user_coordinate_system"][2],

        gaze_data["left_pupil_diameter"],
        gaze_data["right_pupil_diameter"],

        gaze_data["left_gaze_point_validity"],
        gaze_data["right_gaze_point_validity"],
        gaze_data["left_pupil_validity"],
        gaze_data["right_pupil_validity"],
        gaze_data["left_gaze_origin_validity"],
        gaze_data["right_gaze_origin_validity"],
    ])
    print(gaze_data["left_gaze_point_on_display_area"][0],)
    f.flush()

eyetracker.subscribe_to(
    tr.EYETRACKER_GAZE_DATA,
    gaze_callback,
    as_dictionary=True
)

print("Recording... Press Ctrl+C to stop.")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Stop recording...")

eyetracker.unsubscribe_from(tr.EYETRACKER_GAZE_DATA, gaze_callback)
f.close()

print("Saved as tobii_raw_data.csv")
