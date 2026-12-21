number_of_rooms = int(input())
total_free_chairs = 0

for room in range(number_of_rooms):
    free_chairs_in_current_room, visitors = input().split()
    difference = len(free_chairs_in_current_room) - int(visitors)


    if difference < 0:
        print(f"{abs(difference)} more chairs needed in room {room + 1}")

    total_free_chairs += difference



if total_free_chairs >= 0:
    print(f"Game On, {total_free_chairs} free chairs left")




