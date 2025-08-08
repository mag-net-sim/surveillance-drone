from kms_path_planning.path_planner import run_path_planning
from detection.yolo_detector import start_detection
from gps_logging.gps_logger import log_gps

def main():
    print("🚁 Starting surveillance drone mission...")
    
    # Step 1: Path Planning
    run_path_planning("mission.kml")
    
    # Step 2: Start Object Detection
    start_detection(source=0)  # Webcam/Camera
    
    # Step 3: GPS Logging
    log_gps()

if __name__ == "__main__":
    main()
