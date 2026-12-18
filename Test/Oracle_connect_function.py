import oracledb
import LCD_messages
import class_rgb
import I2C_LCD_driver
from configparser import ConfigParser, ExtendedInterpolation
import os

oracledb.init_oracle_client(lib_dir="/opt/oracle/instantclient_23_26")

mymessage = LCD_messages.messages()
sleep_interval = 2
mylcd = I2C_LCD_driver.lcd()
myled = class_rgb.LED()
config = ConfigParser(interpolation=None)
config2 = ConfigParser(interpolation=None)

class Oracle_return_dosimeter:
	
	def setup():
		myled.green(2)	
		mylcd.backlight(0)
		mylcd.lcd_clear()	
		mymessage.message1()
		
	def execute_return(dosi_number, host_name):
		file_name = os.path.dirname(__file__) + '/config.ini'
		file_name_pw = os.path.dirname(__file__) + '/pwconfig.ini'
		config.read(file_name)
		odts_username = config.get('Database','ODTS_username')
		odts_dsn = config.get('Database','ODTS_dsn')

		config2.read(file_name_pw)
		odts_password = config2.get('Password','ODTS_password')

		connection = None
		cursor = None
		try:
			connection = oracledb.connect(
				user=odts_username,
				password=odts_password,
				dsn=odts_dsn)
			if not connection.is_healthy():
				print("Unusable connection. Check the database and network settings.")
				return None
			cursor = connection.cursor()
			result = cursor.callfunc('DOSE_TEST.UPDATE_RETURN_DT', str, [dosi_number, host_name])
			connection.commit()
			if result == 'Error accoured: Dosimeter was already returned':
				return 'Already Returned'
			if result == 'Success: Dosimeter return date updated':
				return 'Successfully Returned'
			return None
		except Exception as error:
			print("ODTS return update failed: {}".format(error))
			if connection is not None:
				connection.rollback()
			return None
		finally:
			if cursor is not None:
				cursor.close()
			if connection is not None:
				connection.close()

#Error accoured: Dosimeter was already returned
#Success: Dosimeter return date updated
