"""Run the resizable Mahjong window and handle input events."""

import pygame

import logic.board_logic
import rendering.board_renderer
from factories.board_factory import create_full_board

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
    logic = logic.board_logic.BoardLogic(board)
    renderer.set_text(f"{logic.get_pair_count()}")

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.WINDOWSIZECHANGED:
                renderer.resize()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                tile = renderer.get_tile_at_coordinates(*event.pos)
                if tile is not None:
                    logic.select_tile(tile)
                else:
                    logic.clear_selected()
                renderer.set_highlighted_tiles(logic.selected_tiles)
                print(tile if tile is not None else "No tile")

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_f:
                    renderer.change_perspective()
                if event.key == pygame.K_s:
                    renderer.set_highlighted_tiles(logic.get_free_tiles())
                if event.key == pygame.K_r:
                    board.shuffle_tiles()

        screen.fill((194, 11, 214))

        if board.needs_sync:
            renderer.set_text(f"{logic.get_pair_count()}")
        renderer.render_board()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
