import sys

if len(sys.argv) < 5:
    event = "Freshers"
    venue = "KLE Tech Hubballi"
    date = "19/11/25"
    organizer = "BCA Department"
    print("No input given. Using default values.")
else:
    event = sys.argv[1]
    venue = sys.argv[2]
    date = sys.argv[3]
    organizer = sys.argv[4]

print("Event Summary:")
print("Event Name :", event)
print("Venue      :", venue)
print("Date       :", date)
print("Organizer  :", organizer)
