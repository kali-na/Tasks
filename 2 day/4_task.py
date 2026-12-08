def rectangle(width, height):
    square = width * height
    perimeter = (width + height) * 2
    
    list = {square, perimeter}
    return list

print(rectangle(5, 4))
