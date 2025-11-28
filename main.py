#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import PySimpleGUI as sg

# 棋盘大小
BOARD_SIZE = 15

# 定义颜色
EMPTY_COLOR = ('#DEB887', '#DEB887')  # 棋盘格子颜色（浅棕色）
BLACK_COLOR = ('black', 'black')      # 黑子颜色
WHITE_COLOR = ('white', 'white')      # 白子颜色

def check_winner(board, row, col, player):
    """检查指定位置的玩家是否获胜
    Args:
        board: 棋盘状态
        row: 当前落子行
        col: 当前落子列
        player: 当前玩家（'黑'或'白'）
    Returns:
        bool: 是否获胜
    """
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]  # 横、竖、正斜、反斜

    for dx, dy in directions:
        count = 1  # 当前落子的位置

        # 正向检查
        for i in range(1, 5):
            nx, ny = row + i * dx, col + i * dy
            if nx < 0 or nx >= BOARD_SIZE or ny < 0 or ny >= BOARD_SIZE or board[nx][ny] != player:
                break
            count += 1

        # 反向检查
        for i in range(1, 5):
            nx, ny = row - i * dx, col - i * dy
            if nx < 0 or nx >= BOARD_SIZE or ny < 0 or ny >= BOARD_SIZE or board[nx][ny] != player:
                break
            count += 1

        # 如果有五子或以上连珠，则获胜
        if count >= 5:
            return True

    return False


def create_board():
    """创建棋盘布局"""
    layout = []

    # 创建15x15的按钮网格
    for row in range(BOARD_SIZE):
        row_layout = []
        for col in range(BOARD_SIZE):
            # 为每个格子创建一个按钮
            button_key = f'cell_{row}_{col}'
            row_layout.append(sg.Button(
                '',
                key=button_key,
                size=(3, 1),
                button_color=EMPTY_COLOR,
                pad=(1, 1),
                enable_events=True
            ))
        layout.append(row_layout)

    # 添加当前玩家显示和游戏信息
    layout.append([sg.Text('当前玩家:', size=(10, 1)),
                   sg.Text('黑方', key='current_player', size=(10, 1), text_color='black')])
    layout.append([sg.Button('新游戏', key='new_game'), sg.Button('退出', key='exit')])

    return layout

def main():
    """主函数"""
    sg.theme('DarkAmber')

    layout = create_board()
    window = sg.Window('五子棋', layout)

    # 游戏状态
    current_player = '黑'  # 黑方先手
    board_state = [['空' for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
    game_over = False  # 游戏结束状态

    while True:
        event, values = window.read()

        if event == sg.WINDOW_CLOSED or event == 'exit':
            break

        if event == 'new_game':
            # 重置游戏
            current_player = '黑'
            board_state = [['空' for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
            game_over = False
            window['current_player'].update('黑方', text_color='black')

            # 重置所有按钮
            for row in range(BOARD_SIZE):
                for col in range(BOARD_SIZE):
                    window[f'cell_{row}_{col}'].update('', button_color=EMPTY_COLOR)
                    window[f'cell_{row}_{col}'].update(disabled=False)

        # 处理棋盘按钮点击
        elif event.startswith('cell_') and not game_over:
            # 解析按钮位置
            _, row, col = event.split('_')
            row, col = int(row), int(col)

            # 检查该位置是否为空
            if board_state[row][col] == '空':
                # 落子
                if current_player == '黑':
                    window[event].update('', button_color=BLACK_COLOR)
                    board_state[row][col] = '黑'
                    # 检查是否获胜
                    if check_winner(board_state, row, col, '黑'):
                        sg.popup('游戏结束', '黑方获胜！', font=('Arial', 16))
                        game_over = True
                        # 禁用所有空按钮
                        for r in range(BOARD_SIZE):
                            for c in range(BOARD_SIZE):
                                if board_state[r][c] == '空':
                                    window[f'cell_{r}_{c}'].update(disabled=True)
                    else:
                        current_player = '白'
                        window['current_player'].update('白方', text_color='white')
                else:
                    window[event].update('', button_color=WHITE_COLOR)
                    board_state[row][col] = '白'
                    # 检查是否获胜
                    if check_winner(board_state, row, col, '白'):
                        sg.popup('游戏结束', '白方获胜！', font=('Arial', 16))
                        game_over = True
                        # 禁用所有空按钮
                        for r in range(BOARD_SIZE):
                            for c in range(BOARD_SIZE):
                                if board_state[r][c] == '空':
                                    window[f'cell_{r}_{c}'].update(disabled=True)
                    else:
                        current_player = '黑'
                        window['current_player'].update('黑方', text_color='black')

                # 禁用已点击的按钮
                window[event].update(disabled=True)

    window.close()

if __name__ == '__main__':
    main()