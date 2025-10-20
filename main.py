import subprocess
import uno
from time import sleep	

def start_libreoffice():
	"""
	runs an instance of soffice from the shell as subprocess in listening mode
	:return process
	"""
	try:
		process = subprocess.Popen([
			'soffice',
#			'--headless',
			'--writer',
			'--accept=socket,host=localhost,port=2002;urp;StarOffice.ServiceManager'
#			'--nofirststartwizard'

			])
		print("LibreOffice process started.")
		return process
	except Exception as e:
		print(f"Failed to start LibreOffice: {e}")		
	return None	

def get_context():
	"""
	:return resolver
	"""
	# Get the uno component context from the PYUNO runtime
	localContext = uno.getComponentContext()

	# create the UnoURLResolver
	resolver = localContext.ServiceManager.createInstanceWithContext( "com.sun.star.bridge.UnoUrlResolver", localContext )

	# connect to the running office
	return resolver.resolve( "uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext" )

def get_desktop(ctx):
	"""
	get the central desktop object.
	:param ctx
	:return desktop
	"""
	return ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop",ctx)


def create_instance(name, servicemanager, context=None):
	if context:
		instance = servicemanager.createInstanceWithContext(name, context)
	else:
		instance = servicemanager.createInstance(name)
	return instance 

def main():
	process = start_libreoffice()
	sleep(1)

	# get the uno component context
	ctx = get_context()
#	print(ctx)

	# get running soffice process as desktop
	desktop = get_desktop(ctx)
	print(f'desktop: {desktop}')

#	# connect to the running office
#	ctx = resolver.resolve("uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext")
#	
#	# create the servicemanager
#	SM = ctx.getServicemanager()
#
#	# get the central desktop object
#	desktop = SM.createInstanceWithContext("com.sun.star.frame.Desktop",ctx)
#
#	# access the current writer document
#	model = desktop.getCurrentComponent()
#
#	# getTitle
#	title = model.getTitle()
#	print(title)
#	# access the documents text property
#	text = model.Text
#
#	# create a cursor 
#	cursor = text.createTextCursor()
#
#	# insert the text into the document
#	text.insertString(cursor, "Hello world", 0)

if __name__ == '__main__':
	main()
		
