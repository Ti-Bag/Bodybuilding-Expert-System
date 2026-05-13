from experta import Fact, Field


class UserProfile(Fact):
    """
    Store user data:
    - fat_percent : body fat percentage (float)
    - experience  : 'beginner' or 'advanced'
    - gender      : 'male' or 'female'
    """
    fat_percent = Field(float, default=0.0)          #  نسبة الدهون  
    experience  = Field(str,   default="beginner")   #  الخبرة    
    gender      = Field(str,   default="male")       #   الجنس 


class Goal(Fact):
    """Represent the system's goal for backward-chaining logic"""
    action = Field(str)