#!/usr/bin/env python3
"""
Example usage of the Digital Clock
Shows different ways to use the clock programmatically
"""

from clock import DigitalClock


def example_1_display_all():
    """Example 1: Display all times"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Display all timezone times")
    print("="*60)

    clock = DigitalClock()
    clock.display_clock()


def example_2_specific_timezone():
    """Example 2: Check specific timezone"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Display specific timezone")
    print("="*60)

    clock = DigitalClock()
    clock.display_single_timezone('US/Eastern')
    clock.display_single_timezone('Asia/Tokyo')


def example_3_add_timezone():
    """Example 3: Add custom timezone"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Add custom timezone")
    print("="*60)

    clock = DigitalClock()
    clock.add_timezone('Asia/Bangkok', 'Bangkok')
    clock.add_timezone('America/Toronto', 'Toronto')
    clock.display_available_zones()


def example_4_list_zones():
    """Example 4: List all available zones"""
    print("\n" + "="*60)
    print("EXAMPLE 4: List all available zones")
    print("="*60)

    clock = DigitalClock()
    clock.display_available_zones()


if __name__ == "__main__":
    print("\n🕐 Digital Clock Examples\n")

    example_1_display_all()
    example_2_specific_timezone()
    example_3_add_timezone()
    example_4_list_zones()

    print("\n" + "="*60)
    print("Examples completed!")
    print("Run 'python3 clock.py' for interactive mode")
    print("="*60 + "\n")
