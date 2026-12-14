
def calc_rect_area(len, br):
    return len * br

def calc_rect_peri(len, br):
    return 2 * (len + br)

if __name__ == "__main__":
    # testing code
    print(f"geometry.py: running module: {__name__}")
    len=10
    br=5
    area = calc_rect_area(len, br)
    print(f"rect area: {area}")
