from graphics.rectangle import area as rect_area, perimeter as rect_perim

import graphics.circle as circle

import graphics._3D_graphics.cuboid as cuboid

import graphics._3D_graphics.sphere as sphere


def main():
    print("=== RECTANGLE (Selective Import) ===")
    l = float(input("Enter length of rectangle: "))
    b = float(input("Enter breadth of rectangle: "))
    print("Rectangle Area:", rect_area(l, b))
    print("Rectangle Perimeter:", rect_perim(l, b))
    print()

    print("=== CIRCLE ===")
    r = float(input("Enter radius of circle: "))
    print("Circle Area:", circle.area(r))
    print("Circle Perimeter:", circle.perimeter(r))
    print()

    print("=== CUBOID (Module Import) ===")
    l_c = float(input("Enter length of cuboid: "))
    w_c = float(input("Enter width of cuboid: "))
    h_c = float(input("Enter height of cuboid: "))
    print("Cuboid Surface Area:", cuboid.area(l_c, w_c, h_c))
    print("Cuboid Total Perimeter/Edge-length:", cuboid.perimeter(l_c, w_c, h_c))
    print()

    print("=== SPHERE (Sub-package Import) ===")
    r_s = float(input("Enter radius of sphere: "))
    print("Sphere Surface Area:", sphere.area(r_s))
    print("Sphere Perimeter (Circumference):", sphere.perimeter(r_s))

if __name__ == "__main__":
    main()
