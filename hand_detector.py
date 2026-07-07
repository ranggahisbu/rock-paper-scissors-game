import cv2
import mediapipe as mp

class HandDetector:
    """
    A class helper to detect hands and recognize gestures (Rock, Paper, Scissors)
    using MediaPipe Hand Tracking.
    """
    def __init__(self, mode=False, max_hands=1, model_complexity=1, detection_con=0.7, track_con=0.5):
        """
        Initialize the MediaPipe Hands object.
        """
        self.mode = mode
        self.max_hands = max_hands
        self.model_complexity = model_complexity
        self.detection_con = detection_con
        self.track_con = track_con
        
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.max_hands,
            model_complexity=self.model_complexity,
            min_detection_confidence=self.detection_con,
            min_tracking_confidence=self.track_con
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.results = None

    def find_hands(self, img, draw=True):
        """
        Process the frame to detect hands and optionally draw the landmarks on the image.
        """
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        
        if self.results.multi_hand_landmarks:
            for hand_lms in self.results.multi_hand_landmarks:
                if draw:
                    self.mp_draw.draw_landmarks(
                        img, hand_lms, self.mp_hands.HAND_CONNECTIONS
                    )
        return img

    def find_position(self, img):
        """
        Get the 2D pixel coordinates (x, y) of the detected hand's landmarks.
        Returns a list of [id, x, y] elements.
        """
        lm_list = []
        if self.results and self.results.multi_hand_landmarks:
            # Detect the first hand only (single-hand mode)
            my_hand = self.results.multi_hand_landmarks[0]
            h, w, c = img.shape
            for id, lm in enumerate(my_hand.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append([id, cx, cy])
        return lm_list

    def detect_gesture(self, lm_list):
        """
        Classifies the gesture based on finger tip and joint positions.
        - Rock: All fingers closed (tips are below PIP joints).
        - Paper: All fingers open (tips are above PIP joints).
        - Scissors: Index and Middle fingers open, Ring and Pinky fingers closed.
        
        Fingers status are checked based on y-coordinates (assuming hand is held vertically pointing up).
        """
        if not lm_list or len(lm_list) < 21:
            return "None"
        
        # Check if the fingers are open:
        # Landmark indices:
        # Index: Tip (8), PIP (6)
        # Middle: Tip (12), PIP (10)
        # Ring: Tip (16), PIP (14)
        # Pinky: Tip (20), PIP (18)
        
        index_open = lm_list[8][2] < lm_list[6][2]
        middle_open = lm_list[12][2] < lm_list[10][2]
        ring_open = lm_list[16][2] < lm_list[14][2]
        pinky_open = lm_list[20][2] < lm_list[18][2]
        
        # We classify Rock, Paper, Scissors:
        if not index_open and not middle_open and not ring_open and not pinky_open:
            return "Rock"
        elif index_open and middle_open and ring_open and pinky_open:
            return "Paper"
        elif index_open and middle_open and not ring_open and not pinky_open:
            return "Scissors"
        else:
            return "Unknown"
