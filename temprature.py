def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit"""
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    """Convert Celsius to Kelvin"""
    return c + 273.15

def fahrenheit_to_celsius(f):
    """Convert Fahrenheit to Celsius"""
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    """Convert Fahrenheit to Kelvin"""
    return celsius_to_kelvin(fahrenheit_to_celsius(f))

def kelvin_to_celsius(k):
    """Convert Kelvin to Celsius"""
    return k - 273.15

def kelvin_to_fahrenheit(k):
    """Convert Kelvin to Fahrenheit"""
    return celsius_to_fahrenheit(kelvin_to_celsius(k))

def convert_temperature(temp, from_scale, to_scale):
    """
    Convert temperature from one scale to another
    
    Args:
        temp (float): Temperature value
        from_scale (str): Source scale ('C', 'F', or 'K')
        to_scale (str): Target scale ('C', 'F', or 'K')
    
    Returns:
        float: Converted temperature
    """
    from_scale = from_scale.upper()
    to_scale = to_scale.upper()
    
    if from_scale == to_scale:
        return temp
    
    # Convert from source scale to target scale
    if from_scale == 'C':
        if to_scale == 'F':
            return celsius_to_fahrenheit(temp)
        elif to_scale == 'K':
            return celsius_to_kelvin(temp)
    elif from_scale == 'F':
        if to_scale == 'C':
            return fahrenheit_to_celsius(temp)
        elif to_scale == 'K':
            return fahrenheit_to_kelvin(temp)
    elif from_scale == 'K':
        if to_scale == 'C':
            return kelvin_to_celsius(temp)
        elif to_scale == 'F':
            return kelvin_to_fahrenheit(temp)
    
    raise ValueError("Invalid scale. Use 'C' for Celsius, 'F' for Fahrenheit, or 'K' for Kelvin")

def get_scale_name(scale):
    """Get full name of temperature scale"""
    scale_names = {'C': 'Celsius', 'F': 'Fahrenheit', 'K': 'Kelvin'}
    return scale_names.get(scale.upper(), 'Unknown')

def display_all_conversions(temp, from_scale):
    """Display temperature in all three scales"""
    from_scale = from_scale.upper()
    scales = ['C', 'F', 'K']
    
    print(f"\nTemperature conversions for {temp}° {get_scale_name(from_scale)}:")
    print("-" * 50)
    
    for scale in scales:
        if scale != from_scale:
            converted = convert_temperature(temp, from_scale, scale)
            symbol = "°" if scale != 'K' else ""
            print(f"{get_scale_name(scale):10}: {converted:.2f}{symbol}")

def main():
    """Main program loop"""
    print("🌡️  Temperature Converter")
    print("=" * 40)
    print("Convert between Celsius (C), Fahrenheit (F), and Kelvin (K)")
    
    while True:
        try:
            print("\nOptions:")
            print("1. Convert specific temperature")
            print("2. Show all conversions")
            print("3. Exit")
            
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == '3':
                print("Goodbye! 👋")
                break
            elif choice in ['1', '2']:
                # Get temperature input
                temp = float(input("Enter temperature value: "))
                from_scale = input("Enter source scale (C/F/K): ").strip()
                
                if from_scale.upper() not in ['C', 'F', 'K']:
                    print("❌ Invalid scale! Please use C, F, or K.")
                    continue
                
                if choice == '1':
                    to_scale = input("Enter target scale (C/F/K): ").strip()
                    if to_scale.upper() not in ['C', 'F', 'K']:
                        print("❌ Invalid scale! Please use C, F, or K.")
                        continue
                    
                    result = convert_temperature(temp, from_scale, to_scale)
                    from_symbol = "°" if from_scale.upper() != 'K' else ""
                    to_symbol = "°" if to_scale.upper() != 'K' else ""
                    
                    print(f"\n✅ {temp}{from_symbol} {get_scale_name(from_scale)} = {result:.2f}{to_symbol} {get_scale_name(to_scale)}")
                
                elif choice == '2':
                    display_all_conversions(temp, from_scale)
            else:
                print("❌ Invalid choice! Please enter 1, 2, or 3.")
                
        except ValueError as e:
            if "invalid literal" in str(e):
                print("❌ Please enter a valid number for temperature.")
            else:
                print(f"❌ Error: {e}")
        except Exception as e:
            print(f"❌ An error occurred: {e}")

# Example usage and testing
if __name__ == "__main__":
    # Run some quick tests
    print("🧪 Quick Tests:")
    print(f"0°C = {convert_temperature(0, 'C', 'F'):.1f}°F = {convert_temperature(0, 'C', 'K'):.1f}K")
    print(f"32°F = {convert_temperature(32, 'F', 'C'):.1f}°C = {convert_temperature(32, 'F', 'K'):.1f}K")
    print(f"273.15K = {convert_temperature(273.15, 'K', 'C'):.1f}°C = {convert_temperature(273.15, 'K', 'F'):.1f}°F")
    print()
    
    # Start the main program
    main()