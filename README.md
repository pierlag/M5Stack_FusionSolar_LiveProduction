# M5Stack FusionSolar Live Production Monitor

A real-time solar production monitoring system for M5Stack devices that displays live data from Huawei FusionSolar installations.

## Overview

This project allows you to monitor your solar panel production in real-time using an M5Stack device. It fetches data from Huawei FusionSolar and displays:
- **Real-time power production** (kW)
- **Daily energy production** (kWh)
- **Monthly energy production** (kWh)
- **Yearly energy production** (kWh)
- **Last update timestamp**

The display automatically refreshes every minute and includes visual indicators using RGB LEDs.

## Hardware Requirements

**M5Stack Station ESP32 IoT Development Kit (RS485 Version)**

Purchase link: [M5Stack Station](https://shop.m5stack.com/products/m5stack-station-esp32-iot-development-kit-rs485-version)
![UIFlow 2.0 Screenshot](img/screen%201%20station.png)

## Software Requirements

- UIFlow 2.0
- Access to a Huawei FusionSolar account with kiosk mode enabled

## Setup Instructions

### 1. Get Your FusionSolar Kiosk URL

1. **Login to FusionSolar**
   - Navigate to [fusionsolar.huawei.com](https://fusionsolar.huawei.com)
   - Sign in with your account credentials

2. **Activate Kiosk Mode**
   - In your FusionSolar portal, enable the Kiosk mode for your station
   - This provides a public view of your solar production data

3. **Retrieve the Kiosk URL**
   - Copy the Kiosk URL, which will be in this format:
   ```
   https://xxx.fusionsolar.huawei.com/pvmswebsite/nologin/assets/build/cloud.html#/kiosk?kk=yyy
   ```
   - Where `xxx` and `yyy` are your unique kiosk identifiers

4. **Transform the URL for API Access**
   - Convert the kiosk URL to the API endpoint format:
   ```
   https://xxx.fusionsolar.huawei.com/rest/pvms/web/kiosk/v1/station-kiosk-file?kk=yyy
   ```
   - Keep the same `xxx` and `yyy` values from your original kiosk URL

### 2. Configure the Code

1. Open `main.py` in your editor
2. Locate line 39 in the `refreshData()` function
3. Replace the URL in the `requests2.get()` call with your transformed API URL:

```python
http_req = requests2.get('https://xxx.fusionsolar.huawei.com/rest/pvms/web/kiosk/v1/station-kiosk-file?kk=yyy', headers={'Content-Type': 'application/json'})
```

**Important:** Replace `xxx` and `yyy` with your actual kiosk identifiers from step 1.

### 3. Deploy to M5Stack

1. **Open UIFlow 2.0**
   - Launch the UIFlow 2.0 development environment
   
   ![UIFlow 2.0 Screenshot](img/screen%20code%20UIFlow.png)

2. **Load the Project**
   - Open the `SolarLiveProduction.m5f2` file in UIFlow 2.0
   - Alternatively, create a new project and import `main.py`

3. **Configure Your Device**
   - Connect your M5Stack Station via USB
   - Select your device in UIFlow 2.0
   - Configure WiFi credentials if not already set

4. **Deploy**
   - Upload the project to your M5Stack device
   - The application will start automatically

## Usage

### Display Information

- **Top Section**: Real-time power production in kW (large display)
- **Bottom Left**: Today's energy production
- **Bottom Center**: Monthly energy production  
- **Bottom Right**: Yearly energy production
- **Top Right**: Last update time (GMT+1)
- **Top Left**: Free memory indicator

### Button Controls

- **Button A (Left)**: Manual refresh of data
- **Button B (Center)**: Force garbage collection to free memory
- **Button C (Right)**: Put device to sleep for 5 seconds

### LED Indicators

- **Red**: Initializing or error state
- **Purple/Magenta**: Fetching data
- **Green**: Data successfully retrieved and displayed

## Features

- **Automatic Updates**: Data refreshes every 60 seconds
- **Power Saving**: Automatic sleep mode after 5 hours (18,000 seconds)
- **Memory Management**: Automatic garbage collection to prevent memory issues
- **Error Handling**: Graceful error recovery with automatic sleep on failures
- **Visual Feedback**: RGB LED status indicators

## Troubleshooting

### Device Not Connecting
- Verify WiFi credentials are correct
- Check that your M5Stack has internet connectivity

### No Data Displayed
- Confirm your kiosk URL is correct and active
- Verify the URL transformation was done correctly
- Check that kiosk mode is still enabled in FusionSolar

### Memory Issues
- The device automatically manages memory
- Manually press Button B to force garbage collection if needed
- Red LED at position 0 indicates low memory

### Data Not Updating
- Check your internet connection
- Verify the FusionSolar service is accessible
- Press Button A to force a manual refresh

## Technical Details

- **Language**: MicroPython
- **Framework**: UIFlow 2.0
- **HTTP Library**: requests2
- **Refresh Interval**: 60 seconds
- **Auto-sleep Timer**: 5 hours
- **Timezone**: GMT+1 (configurable in code)

## Project Structure

```
.
├── main.py                      # Main application code
├── SolarLiveProduction.m5f2    # UIFlow 2.0 project file
└── README.md                    # This file
```

## License

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Contributing

Feel free to fork this project and submit pull requests with improvements.

## Acknowledgments

- Huawei FusionSolar for providing the kiosk API
- M5Stack for the excellent hardware platform
- UIFlow 2.0 for the development environment
