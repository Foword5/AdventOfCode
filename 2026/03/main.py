def q1(grid) : 
    total = 0

    # find a top left
    for t_y in range(len(grid)):
        for l_x in range(len(grid[t_y])):
            if grid[t_y][l_x] == '#':
                # find a bottom left 
                for b_y in range(t_y+1, len(grid)):
                    if grid[b_y][l_x] == '#' :
                        # find other corner
                        size = abs(b_y-t_y)
                        if l_x+size < len(grid[b_y]) and grid[b_y][l_x+size] == '#' and grid[t_y][l_x+size] == '#':
                            total+=1
    return total

def print_square(points, size):
    print(str(points))
    for y in range(size):
        for x in range(size):
            match = 0
            for point in points :
                if point[0] == y and point[1] == x:
                    match+=1
            if match == 0 : 
                print('.', end='')
            else :
                print(match, end='')
        print('')

def q2(grid):

    total = 0
    max_size = len(grid)-1

    # find a first element
    for y1 in range(len(grid)):
        for x1 in range(len(grid[y1])):
            if grid[y1][x1] == '#':
                # find any other further right and down
                for y2 in range(y1,len(grid)):
                    for x2 in range(x1+1,len(grid[y2])):
                        if (y1 != y2 or x1 != x2) and grid[y2][x2] == '#':
                            angle_y = y1 - y2
                            angle_x = x1 - x2

                            point_1 = (y1, x1)
                            point_2 = (y2, x2)
                            point_3 = (y1 - angle_x, x1 + angle_y)
                            point_4 = (y2 - angle_x, x2 + angle_y)

                            if (point_3[0]<0 or point_3[0] > max_size or point_3[1]<0 or point_3[1] > max_size) : 
                                continue
                            if (point_4[0]<0 or point_4[0] > max_size or point_4[1]<0 or point_4[1] > max_size) : 
                                continue
                            if (point_1 == point_3 or point_1 == point_4 or point_2 == point_3 or point_2 == point_4 or point_3==point_4):
                                continue
                            # print_square([point_1, point_2, point_3, point_4], len(grid))


                            # check for other angle
                            if ((grid[point_3[0]][point_3[1]] == '#') and
                                (grid[point_4[0]][point_4[1]] == '#')):
                                total += 1
                                # print("found with angle " + str((angle_y, angle_x)))
                                # print_square([point_1, point_2, point_3, point_4], len(grid))
    return total


if __name__ == "__main__":
    with open("input.txt") as f:
        lines = f.readlines()
        grid = []
        for line in lines :
            grid.append(list(line.strip()))


        print(q2(grid))
