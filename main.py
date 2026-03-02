import os, sys, io
import M5
from M5 import *
from hardware import Timer
from hardware import RGB
import requests2
import time
import json



lbRealTime = None
lbCall = None
titleApp = None
lbMonth = None
lbToday = None
lbYear = None
lbLastUpdate = None
timer1 = None
timer0 = None
rgb = None
http_req = None


RawJson = None
RawHttpGetText = None
FusionJsonText = None
freeMemory = None
FusionJson = None
RealKpiText = None
RealKpiJson = None
getTime = None

# Describe this function...
def refreshData():
  global RawJson, RawHttpGetText, FusionJsonText, freeMemory, FusionJson, RealKpiText, RealKpiJson, getTime, lbRealTime, lbCall, titleApp, lbMonth, lbToday, lbYear, lbLastUpdate, timer1, timer0, rgb, http_req
  try:
    print('Enter Refresh')
    http_req = requests2.get('https://xxx.fusionsolar.huawei.com/rest/pvms/web/kiosk/v1/station-kiosk-file?kk=yyy', headers={'Content-Type': 'application/json'})
    print('Get')
    RawJson = http_req.json()
    print('Close')
    http_req.close()
    gc.collect()
    rgb.set_color(0, 0x33ff33)
    print('Analyste')
    FusionJsonText = (RawJson['data']).replace('&quot;', '"')
    FusionJson = json.loads(FusionJsonText)
    RealKpiText = (str((FusionJson['realKpi']))).replace("'", '"')
    print(RealKpiText)
    RealKpiJson = json.loads(RealKpiText)
    lbRealTime.setText(str((str((RealKpiJson['realTimePower'])) + str(' kw'))))
    lbRealTime.setColor(0x33ff33, 0x000000)
    lbToday.setText(str((str(((str('Today:') + str((RealKpiJson['dailyEnergy']))))) + str('kw'))))
    lbMonth.setText(str((str(((str('Month:') + str((RealKpiJson['monthEnergy']))))) + str('kw'))))
    lbYear.setText(str((str(((str('Year:') + str((RealKpiJson['yearEnergy']))))) + str('kw'))))
    getTime = time.gmtime()
    lbLastUpdate.setText(str((str((getTime[3])) + str(((str(':') + str(((str((getTime[4])) + str(((str(':') + str((getTime[5]))))))))))))))
    lbCall.setText(str((str(((str('(') + str(freeMemory)))) + str(')'))))
    print('End')
    freeMemory2()
    rgb.set_color(6, 0x33ff33)
  except:
    Power.timerSleep(5)


# Describe this function...
def freeMemory2():
  global RawJson, RawHttpGetText, FusionJsonText, freeMemory, FusionJson, RealKpiText, RealKpiJson, getTime, lbRealTime, lbCall, titleApp, lbMonth, lbToday, lbYear, lbLastUpdate, timer1, timer0, rgb, http_req
  RawJson = None
  RawHttpGetText = None
  FusionJsonText = None
  FusionJson = None
  RealKpiText = None
  RealKpiJson = None
  getTime = None
  http_req = None
  gc.collect()
  freeMemory = gc.mem_free()


def timer1_cb(t):
  global lbRealTime, lbCall, titleApp, lbMonth, lbToday, lbYear, lbLastUpdate, timer1, timer0, rgb, http_req, RawJson, RawHttpGetText, FusionJsonText, freeMemory, FusionJson, RealKpiText, RealKpiJson, getTime
  Power.timerSleep(5)


def btnA_wasClicked_event(state):
  global lbRealTime, lbCall, titleApp, lbMonth, lbToday, lbYear, lbLastUpdate, timer1, timer0, rgb, http_req, RawJson, RawHttpGetText, FusionJsonText, freeMemory, FusionJson, RealKpiText, RealKpiJson, getTime
  lbRealTime.setColor(0xcccccc, 0x000000)
  freeMemory2()
  refreshData()


def btnC_wasClicked_event(state):
  global lbRealTime, lbCall, titleApp, lbMonth, lbToday, lbYear, lbLastUpdate, timer1, timer0, rgb, http_req, RawJson, RawHttpGetText, FusionJsonText, freeMemory, FusionJson, RealKpiText, RealKpiJson, getTime
  Power.timerSleep(5)


def btnB_wasClicked_event(state):
  global lbRealTime, lbCall, titleApp, lbMonth, lbToday, lbYear, lbLastUpdate, timer1, timer0, rgb, http_req, RawJson, RawHttpGetText, FusionJsonText, freeMemory, FusionJson, RealKpiText, RealKpiJson, getTime
  print('Collect')
  freeMemory2()
  gc.collect()


def timer0_cb(t):
  global lbRealTime, lbCall, titleApp, lbMonth, lbToday, lbYear, lbLastUpdate, timer1, timer0, rgb, http_req, RawJson, RawHttpGetText, FusionJsonText, freeMemory, FusionJson, RealKpiText, RealKpiJson, getTime
  if freeMemory < 40000:
    Power.timerSleep(5)
  print((str('freeMemory = ') + str(freeMemory)))
  rgb.set_color(6, 0x6600cc)
  rgb.set_color(0, 0x6600cc)
  lbRealTime.setColor(0xcccccc, 0x000000)
  freeMemory2()
  try:
    refreshData()
  except:
    Power.timerSleep(5)



def setup():
  global lbRealTime, lbCall, titleApp, lbMonth, lbToday, lbYear, lbLastUpdate, timer1, timer0, rgb, http_req, RawJson, RawHttpGetText, FusionJsonText, freeMemory, FusionJson, RealKpiText, RealKpiJson, getTime

  M5.begin()
  Widgets.fillScreen(0x000000)
  lbRealTime = Widgets.Label("_.__ kw", 6, 38, 1.0, 0xfbfff9, 0x222222, Widgets.FONTS.DejaVu56)
  lbCall = Widgets.Label("(0)", 3, 20, 1.0, 0xffffff, 0x222222, Widgets.FONTS.DejaVu9)
  titleApp = Widgets.Title("FusionSolar", 3, 0xffffff, 0x0000FF, Widgets.FONTS.DejaVu18)
  lbMonth = Widgets.Label("Month:0.0kw", 85, 115, 1.0, 0xffffff, 0x222222, Widgets.FONTS.DejaVu9)
  lbToday = Widgets.Label("Today:0.0kw", 3, 115, 1.0, 0xffffff, 0x222222, Widgets.FONTS.DejaVu9)
  lbYear = Widgets.Label("Year:0.0 kw", 169, 115, 1.0, 0xffffff, 0x222222, Widgets.FONTS.DejaVu9)
  lbLastUpdate = Widgets.Label("00:00:00", 183, 20, 1.0, 0xffffff, 0x222222, Widgets.FONTS.DejaVu9)

  BtnA.setCallback(type=BtnA.CB_TYPE.WAS_CLICKED, cb=btnA_wasClicked_event)
  BtnC.setCallback(type=BtnC.CB_TYPE.WAS_CLICKED, cb=btnC_wasClicked_event)
  BtnB.setCallback(type=BtnB.CB_TYPE.WAS_CLICKED, cb=btnB_wasClicked_event)

  rgb = RGB()
  rgb.set_brightness(11)
  lbRealTime.setColor(0xcccccc, 0x000000)
  rgb.set_color(0, 0xff0000)
  rgb.set_color(6, 0xff0000)
  time.timezone('GMT+1')
  getTime = time.localtime()
  print(getTime)
  lbLastUpdate.setText(str((str((getTime[3])) + str(((str(':') + str(((str((getTime[4])) + str(((str(':') + str((getTime[5]))))))))))))))
  freeMemory = gc.mem_free()
  print((str('freeMemory = ') + str(freeMemory)))
  time.sleep(1)
  timer0 = Timer(0)
  timer0.init(mode=Timer.PERIODIC, period=60000, callback=timer0_cb)
  timer1 = Timer(1)
  timer1.init(mode=Timer.PERIODIC, period=18000000, callback=timer1_cb)
  refreshData()


def loop():
  global lbRealTime, lbCall, titleApp, lbMonth, lbToday, lbYear, lbLastUpdate, timer1, timer0, rgb, http_req, RawJson, RawHttpGetText, FusionJsonText, freeMemory, FusionJson, RealKpiText, RealKpiJson, getTime
  M5.update()


if __name__ == '__main__':
  try:
    setup()
    while True:
      loop()
  except (Exception, KeyboardInterrupt) as e:
    try:
      from utility import print_error_msg
      print_error_msg(e)
    except ImportError:
      print("please update to latest firmware")
