"""
System Controls Module for Jarvis
==================================
Controls Windows PC settings including:
- Volume (up, down, mute)
- Brightness
- WiFi on/off
- Bluetooth on/off
- Power options (shutdown, restart, sleep, lock)
- Screenshot
- And more...
"""

import subprocess
import ctypes
import os


def run_powershell(command):
    """Run a PowerShell command and return the result."""
    try:
        result = subprocess.run(
            ["powershell", "-Command", command],
            capture_output=True,
            text=True,
            creationflags=subprocess.CREATE_NO_WINDOW
        )
        return result.returncode == 0, result.stdout.strip()
    except Exception as e:
        print(f"PowerShell error: {e}")
        return False, str(e)


def run_cmd(command):
    """Run a CMD command."""
    try:
        subprocess.run(command, shell=True, creationflags=subprocess.CREATE_NO_WINDOW)
        return True
    except Exception as e:
        print(f"CMD error: {e}")
        return False


# ============== VOLUME CONTROLS ==============

def volume_up(amount=10):
    """Increase system volume."""
    # Uses nircmd for reliable volume control, falls back to PowerShell
    ps_cmd = f'''
    $wshell = New-Object -ComObject wscript.shell
    for ($i = 0; $i -lt {amount // 2}; $i++) {{
        $wshell.SendKeys([char]175)
    }}
    '''
    return run_powershell(ps_cmd)


def volume_down(amount=10):
    """Decrease system volume."""
    ps_cmd = f'''
    $wshell = New-Object -ComObject wscript.shell
    for ($i = 0; $i -lt {amount // 2}; $i++) {{
        $wshell.SendKeys([char]174)
    }}
    '''
    return run_powershell(ps_cmd)


def mute_volume():
    """Toggle mute."""
    ps_cmd = '''
    $wshell = New-Object -ComObject wscript.shell
    $wshell.SendKeys([char]173)
    '''
    return run_powershell(ps_cmd)


def set_volume(level):
    """Set volume to a specific level (0-100)."""
    level = max(0, min(100, level))
    ps_cmd = f'''
    $Volume = [AudioManager]::GetMasterVolume()
    Set-MasterVolume -Volume {level}
    '''
    # Alternative using nircmd-style approach
    alt_cmd = f'''
    $obj = New-Object -ComObject WScript.Shell
    1..50 | ForEach-Object {{ $obj.SendKeys([char]174) }}
    1..{level // 2} | ForEach-Object {{ $obj.SendKeys([char]175) }}
    '''
    return run_powershell(alt_cmd)


# ============== BRIGHTNESS CONTROLS ==============

def set_brightness(level):
    """Set screen brightness (0-100)."""
    level = max(0, min(100, level))
    ps_cmd = f'''
    (Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,{level})
    '''
    return run_powershell(ps_cmd)


def brightness_up(amount=20):
    """Increase brightness."""
    ps_cmd = f'''
    $current = (Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightness).CurrentBrightness
    $new = [math]::Min(100, $current + {amount})
    (Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,$new)
    '''
    return run_powershell(ps_cmd)


def brightness_down(amount=20):
    """Decrease brightness."""
    ps_cmd = f'''
    $current = (Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightness).CurrentBrightness
    $new = [math]::Max(0, $current - {amount})
    (Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,$new)
    '''
    return run_powershell(ps_cmd)


# ============== WIFI CONTROLS ==============

def wifi_on():
    """Turn WiFi on."""
    return run_cmd("netsh interface set interface Wi-Fi enabled")


def wifi_off():
    """Turn WiFi off."""
    return run_cmd("netsh interface set interface Wi-Fi disabled")


def get_wifi_status():
    """Get WiFi status."""
    success, output = run_powershell("(Get-NetAdapter -Name 'Wi-Fi').Status")
    return output if success else "Unknown"


# ============== BLUETOOTH CONTROLS ==============

def bluetooth_on():
    """Turn Bluetooth on."""
    ps_cmd = '''
    Add-Type -AssemblyName System.Runtime.WindowsRuntime
    $asTaskGeneric = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
    Function Await($WinRtTask, $ResultType) {
        $asTask = $asTaskGeneric.MakeGenericMethod($ResultType)
        $netTask = $asTask.Invoke($null, @($WinRtTask))
        $netTask.Wait(-1) | Out-Null
        $netTask.Result
    }
    [Windows.Devices.Radios.Radio,Windows.System.Devices,ContentType=WindowsRuntime] | Out-Null
    [Windows.Devices.Radios.RadioState,Windows.System.Devices,ContentType=WindowsRuntime] | Out-Null
    $radios = Await ([Windows.Devices.Radios.Radio]::GetRadiosAsync()) ([System.Collections.Generic.IReadOnlyList[Windows.Devices.Radios.Radio]])
    $bluetooth = $radios | Where-Object { $_.Kind -eq 'Bluetooth' }
    Await ($bluetooth.SetStateAsync('On')) ([Windows.Devices.Radios.RadioAccessStatus])
    '''
    return run_powershell(ps_cmd)


def bluetooth_off():
    """Turn Bluetooth off."""
    ps_cmd = '''
    Add-Type -AssemblyName System.Runtime.WindowsRuntime
    $asTaskGeneric = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
    Function Await($WinRtTask, $ResultType) {
        $asTask = $asTaskGeneric.MakeGenericMethod($ResultType)
        $netTask = $asTask.Invoke($null, @($WinRtTask))
        $netTask.Wait(-1) | Out-Null
        $netTask.Result
    }
    [Windows.Devices.Radios.Radio,Windows.System.Devices,ContentType=WindowsRuntime] | Out-Null
    [Windows.Devices.Radios.RadioState,Windows.System.Devices,ContentType=WindowsRuntime] | Out-Null
    $radios = Await ([Windows.Devices.Radios.Radio]::GetRadiosAsync()) ([System.Collections.Generic.IReadOnlyList[Windows.Devices.Radios.Radio]])
    $bluetooth = $radios | Where-Object { $_.Kind -eq 'Bluetooth' }
    Await ($bluetooth.SetStateAsync('Off')) ([Windows.Devices.Radios.RadioAccessStatus])
    '''
    return run_powershell(ps_cmd)


# ============== POWER CONTROLS ==============

def shutdown_pc(delay=0):
    """Shutdown the PC."""
    return run_cmd(f"shutdown /s /t {delay}")


def restart_pc(delay=0):
    """Restart the PC."""
    return run_cmd(f"shutdown /r /t {delay}")


def sleep_pc():
    """Put PC to sleep."""
    return run_cmd("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")


def lock_pc():
    """Lock the PC."""
    ctypes.windll.user32.LockWorkStation()
    return True


def cancel_shutdown():
    """Cancel a scheduled shutdown."""
    return run_cmd("shutdown /a")


# ============== SCREEN CONTROLS ==============

def take_screenshot():
    """Take a screenshot using Snipping Tool."""
    return run_cmd("snippingtool /clip")


def screen_off():
    """Turn off the screen/monitor."""
    # Send monitor off signal
    ctypes.windll.user32.SendMessageW(0xFFFF, 0x0112, 0xF170, 2)
    return True


# ============== AIRPLANE MODE ==============

def airplane_mode_on():
    """Turn on airplane mode."""
    ps_cmd = '''
    $radioManager = [Windows.Networking.NetworkOperators.NetworkOperatorTetheringManager,Windows.Networking,ContentType=WindowsRuntime]
    # This requires a more complex implementation
    Start-Process ms-settings:network-airplanemode
    '''
    return run_powershell(ps_cmd)


def airplane_mode_off():
    """Turn off airplane mode - opens settings."""
    run_cmd("start ms-settings:network-airplanemode")
    return True


# ============== NIGHT LIGHT ==============

def night_light_on():
    """Turn on night light / blue light filter."""
    ps_cmd = '''
    $regPath = "HKCU:\\Software\\Microsoft\\Windows\\CurrentVersion\\CloudStore\\Store\\DefaultAccount\\Current\\default`$windows.data.bluelightreduction.bluelightreductionstate\\windows.data.bluelightreduction.bluelightreductionstate"
    # Open night light settings as reliable method
    Start-Process ms-settings:nightlight
    '''
    run_cmd("start ms-settings:nightlight")
    return True


def night_light_off():
    """Turn off night light."""
    run_cmd("start ms-settings:nightlight")
    return True


# ============== SYSTEM INFO ==============

def get_battery_status():
    """Get battery percentage and status."""
    ps_cmd = '''
    $battery = Get-WmiObject Win32_Battery
    if ($battery) {
        "$($battery.EstimatedChargeRemaining)% - $($battery.BatteryStatus)"
    } else {
        "No battery detected"
    }
    '''
    success, output = run_powershell(ps_cmd)
    return output if success else "Unable to get battery status"


def get_system_info():
    """Get basic system information."""
    ps_cmd = '''
    $os = Get-CimInstance Win32_OperatingSystem
    $cpu = (Get-WmiObject Win32_Processor).LoadPercentage
    $mem = [math]::Round(($os.FreePhysicalMemory / $os.TotalVisibleMemorySize) * 100, 2)
    "CPU: $cpu% used, Memory: $((100-$mem))% used"
    '''
    success, output = run_powershell(ps_cmd)
    return output if success else "Unable to get system info"


# ============== EMPTY RECYCLE BIN ==============

def empty_recycle_bin():
    """Empty the recycle bin."""
    ps_cmd = "Clear-RecycleBin -Force -ErrorAction SilentlyContinue"
    return run_powershell(ps_cmd)


# ============== CLIPBOARD ==============

def clear_clipboard():
    """Clear the clipboard."""
    ps_cmd = "Set-Clipboard -Value $null"
    return run_powershell(ps_cmd)


def get_clipboard():
    """Get clipboard content."""
    success, output = run_powershell("Get-Clipboard")
    return output if success else ""


# ============== PROCESS MANAGEMENT ==============

def kill_process(process_name):
    """Kill a process by name."""
    return run_cmd(f"taskkill /IM {process_name} /F")


def list_running_apps():
    """List running applications."""
    ps_cmd = "Get-Process | Where-Object {$_.MainWindowTitle -ne ''} | Select-Object -ExpandProperty ProcessName -Unique"
    success, output = run_powershell(ps_cmd)
    return output.split('\n') if success else []


# ============== COMMAND MAPPING ==============

SYSTEM_COMMANDS = {
    # Volume
    "volume up": ("volume_up", "Increasing volume sir"),
    "turn up volume": ("volume_up", "Increasing volume sir"),
    "louder": ("volume_up", "Increasing volume sir"),
    "volume down": ("volume_down", "Decreasing volume sir"),
    "turn down volume": ("volume_down", "Decreasing volume sir"),
    "quieter": ("volume_down", "Decreasing volume sir"),
    "softer": ("volume_down", "Decreasing volume sir"),
    "mute": ("mute_volume", "Toggling mute sir"),
    "unmute": ("mute_volume", "Toggling mute sir"),
    
    # Brightness
    "brightness up": ("brightness_up", "Increasing brightness sir"),
    "increase brightness": ("brightness_up", "Increasing brightness sir"),
    "brighter": ("brightness_up", "Increasing brightness sir"),
    "brightness down": ("brightness_down", "Decreasing brightness sir"),
    "decrease brightness": ("brightness_down", "Decreasing brightness sir"),
    "dimmer": ("brightness_down", "Decreasing brightness sir"),
    "dim screen": ("brightness_down", "Dimming the screen sir"),
    
    # WiFi
    "wifi on": ("wifi_on", "Turning WiFi on sir"),
    "turn on wifi": ("wifi_on", "Turning WiFi on sir"),
    "enable wifi": ("wifi_on", "Enabling WiFi sir"),
    "wifi off": ("wifi_off", "Turning WiFi off sir"),
    "turn off wifi": ("wifi_off", "Turning WiFi off sir"),
    "disable wifi": ("wifi_off", "Disabling WiFi sir"),
    
    # Bluetooth
    "bluetooth on": ("bluetooth_on", "Turning Bluetooth on sir"),
    "turn on bluetooth": ("bluetooth_on", "Turning Bluetooth on sir"),
    "enable bluetooth": ("bluetooth_on", "Enabling Bluetooth sir"),
    "bluetooth off": ("bluetooth_off", "Turning Bluetooth off sir"),
    "turn off bluetooth": ("bluetooth_off", "Turning Bluetooth off sir"),
    "disable bluetooth": ("bluetooth_off", "Disabling Bluetooth sir"),
    
    # Power
    "shutdown": ("shutdown_pc", "Shutting down the PC sir. Goodbye."),
    "shut down": ("shutdown_pc", "Shutting down the PC sir. Goodbye."),
    "turn off computer": ("shutdown_pc", "Shutting down sir. Goodbye."),
    "restart": ("restart_pc", "Restarting the PC sir. See you soon."),
    "reboot": ("restart_pc", "Rebooting sir. See you soon."),
    "sleep": ("sleep_pc", "Putting the PC to sleep sir."),
    "go to sleep": ("sleep_pc", "Putting the PC to sleep sir."),
    "lock": ("lock_pc", "Locking the PC sir."),
    "lock computer": ("lock_pc", "Locking the PC sir."),
    "lock screen": ("lock_pc", "Locking the screen sir."),
    "cancel shutdown": ("cancel_shutdown", "Cancelling shutdown sir."),
    
    # Screen
    "screenshot": ("take_screenshot", "Opening screenshot tool sir."),
    "take screenshot": ("take_screenshot", "Opening screenshot tool sir."),
    "screen off": ("screen_off", "Turning off the screen sir."),
    "turn off screen": ("screen_off", "Turning off the screen sir."),
    "monitor off": ("screen_off", "Turning off the monitor sir."),
    
    # Night light
    "night light on": ("night_light_on", "Opening night light settings sir."),
    "night mode on": ("night_light_on", "Opening night light settings sir."),
    "blue light filter": ("night_light_on", "Opening night light settings sir."),
    "night light off": ("night_light_off", "Opening night light settings sir."),
    
    # Airplane mode
    "airplane mode": ("airplane_mode_on", "Opening airplane mode settings sir."),
    "flight mode": ("airplane_mode_on", "Opening airplane mode settings sir."),
    
    # System
    "battery": ("get_battery_status", None),  # Special: returns status
    "battery status": ("get_battery_status", None),
    "how much battery": ("get_battery_status", None),
    "system info": ("get_system_info", None),
    "system status": ("get_system_info", None),
    
    # Cleanup
    "empty recycle bin": ("empty_recycle_bin", "Emptying recycle bin sir."),
    "empty trash": ("empty_recycle_bin", "Emptying recycle bin sir."),
    "clear clipboard": ("clear_clipboard", "Clipboard cleared sir."),
}


def execute_system_command(command_key):
    """Execute a system command by its key."""
    if command_key not in SYSTEM_COMMANDS:
        return None, None
    
    func_name, response = SYSTEM_COMMANDS[command_key]
    func = globals().get(func_name)
    
    if func:
        result = func()
        # For functions that return info (like battery status)
        if response is None and isinstance(result, str):
            return True, result
        return result, response
    
    return False, "Command not available"


def find_matching_command(user_command):
    """Find a matching system command from user input."""
    user_command = user_command.lower().strip()
    
    # Direct match
    if user_command in SYSTEM_COMMANDS:
        return user_command
    
    # Partial match
    for cmd_key in SYSTEM_COMMANDS:
        if cmd_key in user_command or user_command in cmd_key:
            return cmd_key
    
    return None
