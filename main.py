import cv2
import time
from hand_detector import HandDetector
from game_logic import GameLogic

def draw_text_with_bg(img, text, org, font=cv2.FONT_HERSHEY_SIMPLEX, font_scale=0.8, 
                      color=(255, 255, 255), thickness=2, bg_color=(40, 40, 40), opacity=0.6):
    """
    Draws text on the image with a semi-transparent background box for readability.
    """
    (text_w, text_h), baseline = cv2.getTextSize(text, font, font_scale, thickness)
    x, y = org
    overlay = img.copy()
    cv2.rectangle(overlay, (x - 10, y - text_h - 10), (x + text_w + 10, y + baseline + 10), bg_color, -1)
    cv2.addWeighted(overlay, opacity, img, 1 - opacity, 0, img)
    cv2.putText(img, text, (x, y), font, font_scale, color, thickness)

def main():
    # Initialize Camera
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    # Set resolution to standard 640x480 for smooth performance
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    # Initialize hand detector and game logic
    detector = HandDetector(detection_con=0.7, track_con=0.5)
    game = GameLogic()

    # Game States
    STATE_WAITING = 0
    STATE_COUNTDOWN = 1
    STATE_SHOW_RESULT = 2
    
    current_state = STATE_WAITING
    countdown_start_time = 0
    result_processed = False
    
    player_final_gesture = "None"
    computer_choice = "None"
    round_result = "None"

    # FPS Calculation parameters
    prev_time = 0
    
    print("====================================================")
    # Clear console messages in Indonesian as per user's prompt style
    print("Project 'Rock Paper Scissors Hand Gesture' siap dijalankan.")
    print("Kontrol Keyboard:")
    print("- SPACE : Mulai ronde baru (countdown)")
    print("- R     : Reset skor Player & Computer")
    print("- ESC   : Keluar dari game")
    print("====================================================")

    while True:
        success, frame = cap.read()
        if not success:
            print("Gagal membaca data dari webcam.")
            break

        # Flip the frame horizontally to behave like a mirror
        frame = cv2.flip(frame, 1)
        h, w, c = frame.shape

        # Run hand detection and overlay landmarks
        frame = detector.find_hands(frame, draw=True)
        lm_list = detector.find_position(frame)
        current_gesture = detector.detect_gesture(lm_list)

        # FPS calculation
        curr_time = time.time()
        fps = int(1 / (curr_time - prev_time)) if (curr_time - prev_time) > 0 else 0
        prev_time = curr_time

        # Game State Machine
        if current_state == STATE_WAITING:
            # Display center instructions
            draw_text_with_bg(
                frame, "TEKAN [SPACE] UNTUK MULAI", 
                (int(w/2) - 190, int(h/2)), 
                font_scale=0.9, color=(100, 255, 100), thickness=2
            )
            
            # Show live hand detection
            if current_gesture not in ["None", "Unknown"]:
                draw_text_with_bg(
                    frame, f"Deteksi: {current_gesture}", 
                    (20, h - 80), font_scale=0.7, color=(255, 200, 100)
                )

        elif current_state == STATE_COUNTDOWN:
            elapsed = time.time() - countdown_start_time
            
            if elapsed < 1.0:
                countdown_text = "3..."
                color = (0, 165, 255) # Orange-ish
            elif elapsed < 2.0:
                countdown_text = "2..."
                color = (0, 255, 255) # Yellow
            elif elapsed < 3.0:
                countdown_text = "1..."
                color = (255, 255, 0) # Cyan
            elif elapsed < 4.0:
                countdown_text = "GO!"
                color = (0, 255, 0) # Green
                
                # Lock the gestures exactly once at the GO! moment
                if not result_processed:
                    player_final_gesture = current_gesture
                    if player_final_gesture in ["None", "Unknown"]:
                        computer_choice = game.get_computer_choice()
                        round_result = "Invalid"
                    else:
                        computer_choice = game.get_computer_choice()
                        round_result = game.determine_winner(player_final_gesture, computer_choice)
                    result_processed = True
            else:
                # Transition to showing results screen
                current_state = STATE_SHOW_RESULT

            # Centering countdown text on screen
            font_scale = 3.0 if countdown_text == "GO!" else 2.5
            (text_w, text_h), _ = cv2.getTextSize(countdown_text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, 5)
            draw_text_with_bg(
                frame, countdown_text, 
                (int(w/2) - int(text_w/2), int(h/2) + int(text_h/2)), 
                font_scale=font_scale, color=color, thickness=5, opacity=0.3
            )
            
            # Show live gesture feed during countdown
            if current_gesture not in ["None", "Unknown"]:
                draw_text_with_bg(
                    frame, f"Gesture: {current_gesture}", 
                    (20, h - 80), font_scale=0.7, color=(255, 200, 100)
                )

        elif current_state == STATE_SHOW_RESULT:
            # Map result status to colors and texts
            if round_result == "Win":
                result_color = (80, 255, 100) # Neon Green
                result_text = "PLAYER MENANG!"
            elif round_result == "Lose":
                result_color = (80, 80, 255) # Neon Red
                result_text = "KOMPUTER MENANG!"
            elif round_result == "Draw":
                result_color = (100, 220, 255) # Neon Yellow
                result_text = "HASIL SERI!"
            else:
                result_color = (255, 100, 255) # Pink/Magenta
                result_text = "TIDAK ADA GESTUR!"

            # Display choices
            draw_text_with_bg(
                frame, f"Pemain: {player_final_gesture}", 
                (40, 160), font_scale=0.7, color=(255, 255, 100)
            )
            draw_text_with_bg(
                frame, f"Komputer: {computer_choice}", 
                (w - 240, 160), font_scale=0.7, color=(255, 100, 255)
            )

            # Draw winner announcement
            (text_w, text_h), _ = cv2.getTextSize(result_text, cv2.FONT_HERSHEY_SIMPLEX, 1.2, 3)
            draw_text_with_bg(
                frame, result_text, 
                (int(w/2) - int(text_w/2), int(h/2) + 40), 
                font_scale=1.2, color=result_color, thickness=3, bg_color=(20, 20, 20), opacity=0.8
            )

            # Prompt to continue
            draw_text_with_bg(
                frame, "Tekan [SPACE] untuk Ronde Baru", 
                (int(w/2) - 190, h - 80), font_scale=0.6, color=(200, 200, 200)
            )

        # Top HUD - Scores
        draw_text_with_bg(
            frame, f"PLAYER: {game.player_score}", 
            (20, 50), font_scale=0.7, color=(80, 255, 100), bg_color=(30, 30, 30)
        )
        draw_text_with_bg(
            frame, f"COMPUTER: {game.computer_score}", 
            (w - 180, 50), font_scale=0.7, color=(80, 80, 255), bg_color=(30, 30, 30)
        )

        # FPS indicator at top-center
        draw_text_with_bg(
            frame, f"FPS: {fps}", 
            (int(w/2) - 45, 45), font_scale=0.5, color=(200, 200, 200), thickness=1, opacity=0.4
        )

        # Hotkeys guidelines footer
        draw_text_with_bg(
            frame, "[SPACE]: Main | [R]: Reset Skor | [ESC]: Keluar", 
            (20, h - 20), font_scale=0.5, color=(180, 180, 180), thickness=1, opacity=0.5
        )

        # Show Output frame
        cv2.imshow("Rock Paper Scissors Hand Gesture", frame)

        # Process Key inputs
        key = cv2.waitKey(1) & 0xFF
        if key == 27: # ESC
            break
        elif key == ord(' '): # SPACE
            current_state = STATE_COUNTDOWN
            countdown_start_time = time.time()
            result_processed = False
        elif key in [ord('r'), ord('R')]: # R to reset score
            game.reset_scores()

    cap.release()
    cv2.destroyAllWindows()
    print("Game selesai. Sampai jumpa!")

if __name__ == '__main__':
    main()
