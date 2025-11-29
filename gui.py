import cv2
import numpy as np
from nicegui import events, ui
import base64
import stairmaster
import os

dark = ui.dark_mode()
dark.enable()

class image_class:
    def __init__(self):
        self.name = ''
        self.imgtype = None
        self.content = ''
        self.origin = ''
        self.b64 = ''
        self.schematic = ''
        self.height = 14
        self.width = 25
        self.namespace = 'minecraft'
        self.wood_type = 'spruce'
        self.background = 'dark_oak'
        self.gridlines = False
        self.coordinates = False
        self.export = False
        self.inversed = False
        self.verbose = False

with ui.header():
    ui.label('STAIRMASTER')

image = image_class()

def convert_img(image): # converts image from cv2 to NiceGUI
    _, buffer = cv2.imencode('.jpg', image)
    image_64 = base64.b64encode(buffer)
    return image_64

def refresh_image(image,viewport):
    blocks = (int(image.height),int(image.width))           # height, width

    image.content = stairmaster.pixelate(image.origin,blocks,image.verbose)

    image.content = stairmaster.grayscale(image.content,image.export,image.verbose)

    image.content = stairmaster.black_white(image=image.content,export=image.export,verbose=image.verbose)

    image.content, quarters, v_low, v_high = stairmaster.quarter(image.content,blocks,image.gridlines,image.coordinates,image.verbose)

    quarters_norm = stairmaster.normalize(quarters=quarters,blocks=blocks,v_low=v_low,v_high=v_high,inversed=image.inversed,verbose=image.verbose)

    all_blocks_nick = stairmaster.filter_positions(quarters_norm,blocks)

    image.schematic = stairmaster.set_block(all_blocks_nick,blocks,image.namespace,image.wood_type,image.verbose)

    image.content = stairmaster.render_blocks(all_blocks_nick=all_blocks_nick,blocks=blocks,wood_type=image.wood_type,background=image.background,gridlines=image.gridlines,coords=image.coordinates,verbose=image.verbose)

    image.b64 = convert_img(image.content) # convert to NiceGUI
    
    viewport.force_reload
    ui.notify(f'Converted {image.name}!')
    if image.verbose: print('---------------------------------')

def export_image(image):
    blocks = (int(image.height),int(image.width))           # height, width
    stairmaster.schematic(image.schematic,image.name,blocks,"X:\\Minecraft\\schematics\\stairmaster",image.namespace,image.background)
    ui.notify(f'Exported {image.name}!')

def handle_upload(e: events.UploadEventArguments):
    image.name = e.name
    image.imgtype = e.type
    ui.notify(f'Uploaded {image.name}')
    image_data = e.content.read()
    nparr = np.fromstring(image_data, np.uint8)
    image.content = cv2.imdecode(nparr,cv2.IMREAD_UNCHANGED) # cv2.IMREAD_COLOR in OpenCV 3.1
    image.origin = cv2.imdecode(nparr,cv2.IMREAD_UNCHANGED)
    # image_data = base64.b64encode(image_data)
    upload_card.clear()
    upload_card.classes('w-full')
    # upload.set_visibility(False)
    stairmaster_run()
    

def stairmaster_run():
    print('STAIRMASTER')
    print('---------------------------------')
    # blocks = (14,22) # height, width
    # image.height, image.width = blocks
    # block_type = ('minecraft','spruce')

    with ui.row():
        ui.number(label='Height',precision=0,min=1,max=128).bind_value(image,'height')
        ui.icon('close').classes('h-2/3')
        ui.number(label='Width',precision=0,min=1,max=128).bind_value(image,'width')
        wood_type_button = ui.select({
                'acacia':'Acacia Wood',
                'birch':'Birch Wood',
                'crimson':'Crimson Wood',
                'dark_oak':'Dark Oak Wood',
                'jungle':'Jungle Wood',
                'mangrove':'Mangrove Wood',
                'oak':'Oak Wood',
                'spruce':'Spruce Wood',
                'warped':'Warped Wood'
                    },label='Wood Type',value='spruce').bind_value(image,'wood_type')
        bg_switch = ui.switch('Background')
        with ui.row().bind_visibility_from(bg_switch,'value'):
            bg_type_button = ui.select({
                '':'None',
                'acacia':'Acacia Wood',
                'birch':'Birch Wood',
                'crimson':'Crimson Wood',
                'dark_oak':'Dark Oak Wood',
                'jungle':'Jungle Wood',
                'mangrove':'Mangrove Wood',
                'oak':'Oak Wood',
                'spruce':'Spruce Wood',
                'warped':'Warped Wood'
                    },label='Wood Type',value='dark_oak').bind_value(image,'background')
            
        apply_button = ui.button('Apply',on_click=lambda: refresh_image(image,viewport))
        export_button = ui.button('Export',on_click=lambda: export_image(image)).bind_enabled_from(image,'schematic')

    with ui.row():
        advanced_switch = ui.switch('Advanced Options')
        with ui.row().bind_visibility_from(advanced_switch,'value'):
            gridlines_box = ui.checkbox('Gridlines').bind_value(image,'gridlines')
            coordinates_box = ui.checkbox('Coordinates').bind_value(image,'coordinates')
            export_box = ui.checkbox('Export Steps').bind_value(image,'export')
            inversed_box = ui.checkbox('Inverse').bind_value(image,'inversed')
            verbose_box = ui.checkbox('Verbose').bind_value(image,'verbose')
    
    image.b64 = convert_img(image.content)
    # viewport = ui.interactive_image(f'data:{e.type};base64,{image_64.decode()}').classes('w-[1024px] border')
    image_type = image.imgtype
    viewport = ui.interactive_image().bind_source_from(image, 'b64', backward=lambda image: f'data:{image_type};base64,{image.decode()}').classes('w-fit border')

with ui.card().classes('w-1/3 self-center') as upload_card:
    upload = ui.upload(on_upload=handle_upload,max_files=1).props('accept=.png,.jpeg,.jpg,.webp,.bmp,.tiff').classes('w-full')
    with ui.card_section():
        instructions = ui.label('Get started by uploading an image').bind_visibility_from(upload,'visible')

with ui.footer():
    ui.button('restart app', on_click=lambda: os.utime('gui.py'))

ui.run(native=True, window_size=(1074, 920), fullscreen=False)