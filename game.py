import numpy as np
import cv2
import os
import random


class Piece:
    def __init__(self, image_path, canvas_width, row=0, velocity=1):
        self.image = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
        self.resize(random.choice([0.9, 1, 1.1]))
        self.height, self.width, _ = self.image.shape
        self.canvas_width = canvas_width
        column = self.rand_start_location()
        self.position = np.array([row, column], dtype=np.uint)
        self.velocity = velocity
        edges = self.get_edges()
        for channel in range(3):
            self.image[:, :, channel][edges == 255] = random.choice([0, 255])


    def move(self, placed_pieces, canvas_height):
        for _ in range(self.velocity):
            self.position[0] += 1
            if self.check_collision(placed_pieces, canvas_height):
                return False
        return True

    def is_reached_end(self):
        return self.position[0] < 10

    def draw(self, canvas):
        row, column = int(self.position[0]), int(self.position[1])
        canvas_section = canvas[row:row + self.height, column:column + self.width]
        canvas_section[:,:,:] = self.get_piece_with_opacity(canvas_section)

    def check_collision(self, placed_pieces, canvas_height):
        row, column = int(self.position[0]), int(self.position[1])
        if row + self.height >= canvas_height:
            return True
        for piece in placed_pieces:
            intersection_row = max(row, int(piece.position[0]))
            intersection_column = max(column, int(piece.position[1]))
            intersection_height = min(row + self.height, int(piece.position[0]) + piece.height) - intersection_row
            intersection_width = min(column + self.width, int(piece.position[1]) + piece.width) - intersection_column

            if intersection_height > 0 and intersection_width > 0:
                return self.check_intersection_in_bbox(piece, intersection_row, intersection_column, intersection_height, intersection_width)
        return False

    # 8 implemented😜
    def get_piece_with_opacity(self, canvas_section):
        for i in range(self.height):
            for j in range(self.width):
                if(self.image[i,j,3]==0):
                    for chanel in range(3):
                        self.image[i][j][chanel]=canvas_section[i][j][chanel]
        return self.image[:, :, :3]

    # 9 should be implementing
    def check_intersection_in_bbox(self, piece, intersection_row, intersection_column, intersection_height, intersection_width):

         #for i in range(self.height):
         #    for j in range(self.width):

        return  True

    # 5 implemented😉
    def resize(self, scale_factor):
        self.height, self.width, _ = self.image.shape
        self.image=cv2.resize(self.image,(int(self.width*scale_factor),int(self.height*scale_factor)))

    # 4 implemented😊
    def rand_start_location(self):
        return random.choice([0, 1, self.canvas_width-self.width])

    # 3 implemented👍
    def move_left(self, step=10):
        if (self.position[1] >= step):
            self.position[1]-=step
        elif(self.position[1]>0):
            self.position[1]=0
    # 2 implemented🤩
    def move_right(self, step=10):
         if (self.position[1] <= self.canvas_width-step-self.width):
             self.position[1]+=step
         elif(self.position[1]<self.canvas_width-self.width):
             self.position[1]=self.canvas_width-self.width
    # 1 implemented🤓
    def speed(self, multiplier=2):
        self.velocity*=multiplier

    # 6 implemented😌
    def get_edges(self):
        img_blur = cv2.GaussianBlur(self.image, (3,3), 0)
        edges = cv2.Canny(img_blur, 0, 255)
        return edges

# 7 implemented🥱
def blur_image(img, ksize = (9, 9), sigma = 0):
    img=cv2.GaussianBlur(img, ksize, sigma)
    return img


class TetrisGame:
    def __init__(self, canvas_path, pieces_folder):
        self.canvas_image_orig = blur_image(cv2.imread(canvas_path))
        self.canvas_height, self.canvas_width, _ = self.canvas_image_orig.shape
        self.pieces_paths = [os.path.join(pieces_folder, f) for f in os.listdir(pieces_folder)]
        self.placed_pieces = []
        self.current_piece = self.rand_piece()
        self.window_name = 'Tetris'

    def rand_piece(self):
        piece_path = random.choice(self.pieces_paths)
        return Piece(piece_path, self.canvas_width)

    def run(self):
        cv2.namedWindow(self.window_name, cv2.WINDOW_NORMAL)
        while True:
            canvas = self.canvas_image_orig.copy()
            if not self.current_piece.move(self.placed_pieces, self.canvas_height):
                if self.current_piece.is_reached_end():
                    print("Game Over")
                    break
                self.placed_pieces.append(self.current_piece)
                self.current_piece = self.rand_piece()

            for piece in self.placed_pieces:
                piece.draw(canvas)
            self.current_piece.draw(canvas)

            cv2.imshow(self.window_name, canvas)
            key = cv2.waitKey(1)
            if key == ord('l'):
                self.current_piece.move_left()
            elif key == ord('r'):
                self.current_piece.move_right()
            elif key == ord('s'):
                self.current_piece.speed()

        cv2.waitKey()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    canvasPath = r'Canvas.png'
    piecesRootFolder = r'TetrisImages'
    game = TetrisGame(canvasPath, piecesRootFolder)
    game.run()
