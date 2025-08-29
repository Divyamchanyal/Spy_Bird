#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist

def bird_fly():
    rospy.init_node("spy_bird_control", anonymous=True)
    pub = rospy.Publisher("/spy_bird/cmd_vel", Twist, queue_size=10)
    rate = rospy.Rate(10)

    print("Type 'fly' to make the bird fly, 'stop' to stop, 'exit' to quit")

    while not rospy.is_shutdown():
        cmd = input("Enter command: ").strip().lower()
        twist = Twist()

        if cmd == "fly":
            twist.linear.z = 1.0    
            twist.linear.x = 1.0    
            pub.publish(twist)
            print("Bird is flying...")
        elif cmd == "stop":
            twist.linear.x = 0.0
            twist.linear.z = 0.0
            pub.publish(twist)
            print("Bird stopped.")
        elif cmd == "exit":
            print("Exiting...")
            break
        else:
            print("Unknown command. Use 'fly', 'stop', or 'exit'.")

        rate.sleep()

if __name__ == "__main__":
    try:
        bird_fly()
    except rospy.ROSInterruptException:
        pass