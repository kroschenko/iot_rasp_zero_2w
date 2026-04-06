import smbus2
import time

I2C_ADDR = 0x38
bus = smbus2.SMBus(1)

def read_aht10():
   bus.write_i2c_block_data(I2C_ADDR, 0xAC, [0x33, 0x00])
   time.sleep(0.1)

   data = bus.read_i2c_block_data(I2C_ADDR, 0x0, 6)
   
   humidity = ((data[1] << 12) | (data[2] << 4) | (data[3] >> 4))
   humidity = (humidity / 1048576) * 100

   temp = ((data[3] & 0x0F) << 16) | (data[4] << 8) | data[5]
   temp = (temp / 1048576) * 200 - 50

   return {"temp": temp, "hum": humidity}

