import pygame
from factories.board_factory import create_full_board
import rendering.board_renderer


if __name__ == "__main__":
    x = 1500
    y = 1100

    pygame.init()
    screen = pygame.display.set_mode((x, y), pygame.RESIZABLE)
    pygame.display.set_caption("Mahjong Py")
    clock = pygame.time.Clock()
    running = True

    board = create_full_board()
    renderer = rendering.board_renderer.BoardRenderer(board, screen)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # if event.type == pygame.WINDOWSIZECHANGED:
            #     scaled_board, board_rect = scale_board(
            #         board_surface, screen.get_rect()
            #     )
            #
            # if event.type == pygame.KEYDOWN:
            #     keys = pygame.key.get_pressed()
            #     if keys[pygame.K_f]:
            #         flip_x = True
            #         flip_y = False
            #         image = pygame.transform.flip(image, flip_x, flip_y)
            #
            #         face_offset_x = (
            #             IMAGE_SIZE[0] - FACE_OFFSET[0] - EMPTY_TILE_FACE_PNG_WIDTH
            #             if flip_x else FACE_OFFSET[0]
            #         )
            #         face_offset_y = (
            #             IMAGE_SIZE[1] - FACE_OFFSET[1] - EMPTY_TILE_FACE_PNG_HEIGHT
            #             if flip_y else FACE_OFFSET[1]
            #         )
            #
            #         board_surface.fill((194, 11, 214))
            #         for tile, rect in tile_rects.items():
            #             board_surface.blit(
            #                 image,
            #                 (rect.x - face_offset_x, rect.y - face_offset_y),
            #             )
            #         scaled_board, board_rect = scale_board(
            #             board_surface, screen.get_rect()
            #         )

        screen.fill((194, 11, 214))

        renderer.render_board()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
