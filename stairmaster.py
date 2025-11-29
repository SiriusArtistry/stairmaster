import cv2
import numpy as np
import math
import os
import mcschematic
import copy
import math
os.system('cls')

def load_image(image_path=False,verbose=False):
    # Load the image
    image = cv2.imread(image_path)
    if image_path:
        image_name = os.path.basename(image_path)
        if verbose: print('image: ', image_name)
    else: image_name = "image"

    #get size
    height, width, channels = image.shape
    if verbose: print ('h: {} w: {} c: {}'.format(height, width, channels))

    # crop square center
    x = height if height < width else width
    y = height if height < width else width
    # image = image[0:y, int(x/4):int(x+(x/4))]

    return image, image_name

def pixelate(image,blocks=(8,8),verbose=False):
    small_square = (blocks[0]*2,blocks[1]*2)
    big_square = (blocks[0]*100,blocks[1]*100)
    # pixelate
    image = cv2.resize(image, (small_square[1],small_square[0]), interpolation=cv2.INTER_LINEAR)
    image = cv2.resize(image, (big_square[1],big_square[0]),interpolation=cv2.INTER_NEAREST)
    if verbose: print('pixelated...')
    return image

def grayscale(image,export=False,verbose=False):
    # Convert to grayscale
    try:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        if verbose: print('grayscaled...')
        if export: cv2.imwrite("images/generated/00_grayscale_image.png", image)
        return image
    except:
        print("Can't grayscale this image!")
        return image

def black_white(image,export=False,verbose=False):
    # Convert to B & W
    # (thresh, bw_image) = cv2.threshold(gray_image, 128, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
    div = 90
    qu_image = image // div * div + div // 2

    image = cv2.cvtColor(qu_image, cv2.COLOR_GRAY2RGB)
    if verbose: print('black and white...')
    if export: cv2.imwrite("images/generated/01_reduced_image.png", image)
    return image

def quarter(image,blocks=(8,8),gridlines=False,coords=False,verbose=False):
    # quarters
    big_square = (blocks[0]*100,blocks[1]*100)
    space = min(big_square)/min(blocks)
    if verbose: print('space: ',space)
    hf_space = space/2
    quarters = [[[[0,0],[0,0]] for column in range(blocks[1])] for row in range(blocks[0])]
    v_high = 0
    v_low = 255

    for x in range(blocks[1]):
        for y in range(blocks[0]):
            x_space = x*space
            y_space = y*space
            qx_space = int(x_space/2)
            qy_space = int(y_space/2)
            
            qtr_image = image[int(y_space):int(y_space+space),int(x_space):int(x_space+space)]

            for i in range(2):
                for j in range(2):
                    i_space = i*hf_space
                    j_space = j*hf_space

                    qq_image = qtr_image[int(j_space):int(j_space+hf_space),int(i_space):int(i_space+hf_space)]

                    qq_image = cv2.cvtColor(qq_image, cv2.COLOR_RGB2HSV)
                    qq_val = int(cv2.mean(qq_image)[2])
                    if qq_val > v_high: v_high = qq_val
                    if qq_val < v_low: v_low = qq_val
                    quarters[y][x][j][i] = qq_val
                    # print(quarters)
    if verbose:
        print('v_h: {} v_l: {} '.format(v_high,v_low))
        print('quartered...')
    if gridlines:
        # gridlines
        color = (0,0,255)
        for x in range(blocks[1]+1):
            image = cv2.line(image, (int(x*space), 0), (int(x*space), big_square[0]), color, 1)
        for y in range(blocks[0]+1):
            image = cv2.line(image, (0, int(y*space)), (big_square[1], int(y*space)), color, 1)

        cv2.imwrite('images/generated/02_grid_image.png', image)
    if coords:
        # coordinates 
        font = cv2.FONT_HERSHEY_SIMPLEX
        fontScale = 0.5
        color = (0, 0, 255)
        thickness = 2
        for x in range(blocks[1]):
            for y in range(blocks[0]):
                x_space = x*space
                y_space = y*space
                image = cv2.putText(image, '{},{}'.format(x,y), (int(x_space+space/4),int(y_space+space/4)), font, 
                        fontScale, color, thickness, cv2.LINE_AA)
        cv2.imwrite('images/generated/03_coord_image.png', image)

    return image, quarters, v_low, v_high

def num_to_range(num, inMin, inMax, outMin, outMax):
    return outMin + (float(num - inMin) / float(inMax - inMin) * (outMax
                    - outMin))

def normalize(quarters,blocks,v_low,v_high,norm_low=-1,norm_high=1,inversed=False,verbose=False):
    quarters_norm = quarters

    for x in range(blocks[1]):
        for y in range(blocks[0]):
            for i in range(2):
                for j in range(2):
                    if inversed:
                        norm = num_to_range(quarters[y][x][j][i],v_high,v_low,norm_low,norm_high)
                    else:
                        norm = num_to_range(quarters[y][x][j][i],v_low,v_high,norm_low,norm_high)
                    quarters_norm[y][x][j][i] = round(norm)

    # print(quarters_norm)
    if verbose: print('normalized...')
    return quarters_norm

def filter_positions(quarters_norm,blocks,verbose=False):
    # filter invalid positions
    from blocks import valid_pos

    all_blocks_nick = quarters_norm
    for x in range(blocks[1]):
        for y in range(blocks[0]):
            block_norm = all_blocks_nick[y][x]
            
            if block_norm in valid_pos.values():
                block_name = list(valid_pos.keys())[list(valid_pos.values()).index(block_norm)]

                # print('block {},{}:\t{} \t\t found: {}'.format(x,y,block_norm,block_name))
            else:
                print('block {},{}:\t{} \t\t INVALID'.format(x,y,block_norm))
                say = [[0,0],[0,0]]
                for i in range(2):
                    for j in range(2):
                        if block_norm[j][i] == -1: say[j][i] = '⬛'
                        if block_norm[j][i] ==  0: say[j][i] = '▦'
                        if block_norm[j][i] ==  1: say[j][i] = '⬜'
                print(say[0])
                print(say[1])
                block_name = 'air_99'
            
            all_blocks_nick[y][x] = block_name
    if verbose: print('filtered...')
    return all_blocks_nick

def set_block(all_blocks_nick,blocks,namespace='minecraft',wood_type='spruce',verbose=False):
    # rename to actual block states
    all_blocks_set = copy.deepcopy(all_blocks_nick)
    from blocks import block_names
    for x in range(blocks[1]):
        for y in range(blocks[0]):
            this_block = all_blocks_set[y][x][:len(all_blocks_set[y][x])-3]
            all_blocks_set[y][x] = namespace + ':' + block_names[this_block].replace('wooden',wood_type)
    if verbose: print('block names set...')
    return all_blocks_set

def render_blocks(all_blocks_nick,blocks,size=100,namespace='minecraft',wood_type='spruce', background='dark_oak',gridlines=False,coords=False,verbose=False):
    image = np.zeros((blocks[0]*size,blocks[1]*size,3), np.uint8)
    wood_image = cv2.imread('images/{}/{}_planks.png'.format(namespace,wood_type))
    trapdoor_image = cv2.imread('images/{}/{}_trapdoor.png'.format(namespace,wood_type))
    if background and background != 'air':
            bg_image = cv2.imread('images/{}/{}_planks.png'.format(namespace,background))
            bg_image = cv2.resize(bg_image, (size,size),interpolation=cv2.INTER_NEAREST)

    wood_image = cv2.resize(wood_image, (size,size),interpolation=cv2.INTER_NEAREST)
    trapdoor_image = cv2.resize(trapdoor_image, (size,size),interpolation=cv2.INTER_NEAREST)

    for x in range(blocks[1]):
        for y in range(blocks[0]):
            x_space = x*size
            y_space = y*size

            if background and background != 'air': image[int(y_space):int(y_space+size),int(x_space):int(x_space+size)] = cv2.addWeighted(bg_image,1,bg_image,0, -24)

            this_block = all_blocks_nick[y][x][:len(all_blocks_nick[y][x])-3]

            match this_block:
                case 'air'                      : pass
                case 'full_block'               : image[int(y_space):int(y_space+size),int(x_space):int(x_space+size)] = wood_image
                case 'bottom_slab'              : image[int(y_space+(size/2)):int(y_space+size),int(x_space):int(x_space+size)] = wood_image[int(size/2):size,0:size]
                case 'top_slab'                 : image[int(y_space):int(y_space+(size/2)),int(x_space):int(x_space+size)] = wood_image[0:int(size/2),0:size]
                case 'bottom_trapdoor'          : image[int(y_space+math.ceil(size-(size/16)*3)):int(y_space+size),int(x_space):int(x_space+size)] = trapdoor_image[int(math.ceil(size-(size/16)*3)):size,0:size]
                case 'top_trapdoor'             : image[int(y_space):int(y_space+math.ceil((size/16)*3)),int(x_space):int(x_space+size)] = trapdoor_image[0:int(math.ceil((size/16)*3)),0:size]
                case 'left_trapdoor'            : image[int(y_space):int(y_space+size),int(x_space):int(x_space+math.ceil((size/16)*3))] = cv2.rotate(trapdoor_image[0:int(math.ceil((size/16)*3)),0:size], cv2.ROTATE_90_COUNTERCLOCKWISE)
                case 'right_trapdoor'           : image[int(y_space):int(y_space+size),int(x_space+math.ceil(size-(size/16)*3)):int(x_space+size)] = cv2.rotate(trapdoor_image[int(math.ceil(size-(size/16)*3)):size,0:size], cv2.ROTATE_90_CLOCKWISE)
                case 'center_trapdoor'          : image[int(y_space):int(y_space+size),int(x_space):int(x_space+size)] = cv2.addWeighted(trapdoor_image,1,trapdoor_image,0, -24)
                case 'bottom_stair'             : 
                                                image[int(y_space):int(y_space+(size/2)),int(x_space):int(x_space+size)] = cv2.addWeighted(wood_image[0:int(size/2),0:size],1,wood_image[0:int(size/2),0:size],0, -24)
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space):int(x_space+size)] = wood_image[int(size/2):size,0:size]
                case 'top_stair'                :
                                                image[int(y_space):int(y_space+(size/2)),int(x_space):int(x_space+size)] = wood_image[0:int(size/2),0:size]
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space):int(x_space+size)] = cv2.addWeighted(wood_image[int(size/2):size,0:size],1,wood_image[int(size/2):size,0:size],0, -24)
                case 'left_bottom_stair'        :
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space):int(x_space+size)] = wood_image[int(size/2):size,0:size]
                                                image[int(y_space):int(y_space+(size/2)),int(x_space):int(x_space+int(size/2))] = wood_image[0:int(size/2),0:int(size/2)]
                case 'right_bottom_stair'       :
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space):int(x_space+size)] = wood_image[int(size/2):size,0:size]
                                                image[int(y_space):int(y_space+(size/2)),int(x_space+int(size/2)):int(x_space+size)] = wood_image[0:int(size/2),0:int(size/2)]
                case 'left_top_stair'           :
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space):int(x_space+int(size/2))] = wood_image[int(size/2):size,0:int(size/2)]
                                                image[int(y_space):int(y_space+(size/2)),int(x_space):int(x_space+size)] = wood_image[0:int(size/2),0:size]
                case 'right_top_stair'          :
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space+int(size/2)):int(x_space+size)] = wood_image[int(size/2):size,int(size/2):size]
                                                image[int(y_space):int(y_space+(size/2)),int(x_space):int(x_space+size)] = wood_image[0:int(size/2),0:size]
                case 'bottom_outer_left_stair'  :
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space):int(x_space+size)] = wood_image[int(size/2):size,0:size]
                                                image[int(y_space):int(y_space+(size/2)),int(x_space):int(x_space+int(size/2))] = cv2.addWeighted(wood_image[0:int(size/2),0:int(size/2)],1,wood_image[0:int(size/2),0:int(size/2)],0, -24)
                case 'top_outer_left_stair'     :
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space):int(x_space+int(size/2))] = cv2.addWeighted(wood_image[int(size/2):size,0:int(size/2)],1,wood_image[int(size/2):size,0:int(size/2)],0, -24)
                                                image[int(y_space):int(y_space+(size/2)),int(x_space):int(x_space+size)] = wood_image[0:int(size/2),0:size]
                case 'bottom_outer_right_stair' :
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space):int(x_space+size)] = wood_image[int(size/2):size,0:size]
                                                image[int(y_space):int(y_space+(size/2)),int(x_space+(size/2)):int(x_space+size)] = cv2.addWeighted(wood_image[int(size/2):size,0:int(size/2)],1,wood_image[int(size/2):size,0:int(size/2)],0, -24)
                case 'top_outer_right_stair'    :
                                                image[int(y_space+(size/2)):int(y_space+size),int(x_space+int(size/2)):int(x_space+size)] = cv2.addWeighted(wood_image[int(size/2):size,0:int(size/2)],1,wood_image[int(size/2):size,0:int(size/2)],0, -24)
                                                image[int(y_space):int(y_space+(size/2)),int(x_space):int(x_space+size)] = wood_image[0:int(size/2),0:size]
                case 'bottom_inner_left_stair'  :
                                                pass
                case 'top_inner_left_stair'     : pass
                case 'bottom_inner_right_stair' : pass
                case 'top_inner_right_stair'    : pass
                case _                          : pass
        
    if gridlines:
        # gridlines
        space = size
        color = (0,0,255)
        for x in range(blocks[1]+1):
            image = cv2.line(image, (int(x*space), 0), (int(x*space), blocks[0]*size), color, 1)
        for y in range(blocks[0]+1):
            image = cv2.line(image, (0, int(y*space)), (blocks[1]*size, int(y*space)), color, 1)

    if coords:
        # coordinates 
        space = size
        font = cv2.FONT_HERSHEY_SIMPLEX
        fontScale = 0.5
        color = (0, 0, 255)
        thickness = 2
        for x in range(blocks[1]):
            for y in range(blocks[0]):
                x_space = x*space
                y_space = y*space
                image = cv2.putText(image, '{},{}'.format(x,y), (int(x_space+space/4),int(y_space+space/4)), font, 
                        fontScale, color, thickness, cv2.LINE_AA)
            
    cv2.imwrite('images/generated/04_blocks_image.png', image)
    if verbose: print('blocks rendered...')
    return image
    # cv2.imshow("Image", image)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()

def schematic(all_blocks,image_name,blocks,path,namespace='minecraft',background=False):
    # put all blocks in a schematic
    schem = mcschematic.MCSchematic()

    for x in range(blocks[1]):
        for y in range(blocks[0]):
            schem.setBlock((x,-y,0), all_blocks[y][x])
            if background:
                schem.setBlock((x,-y,-1), '{}:{}_planks'.format(namespace,background))

    schem.save(path, '{}_{}x{}_stairmaster'.format(image_name.split('.')[0],blocks[1],blocks[0]), mcschematic.Version.JE_1_20_1)
    print('schematic saved...')


def run_all(export=True,verbose=True):
    blocks = (14,22) # height, width
    # blocks = (14,22) # height, width


    image, image_name = load_image("images/checker.jpg",verbose)

    image = pixelate(image,blocks,verbose)

    image = grayscale(image,export,verbose)

    image = black_white(image,export,verbose)

    image, quarters, v_low, v_high = quarter(image,blocks,True,False,True)

    quarters_norm = normalize(quarters=quarters,blocks=blocks,v_low=v_low,v_high=v_high,verbose=verbose)

    all_blocks_nick = filter_positions(quarters_norm,blocks)

    all_blocks = set_block(all_blocks_nick,blocks,'minecraft','spruce',verbose)

    render_blocks(all_blocks_nick,blocks)

    schematic(all_blocks,image_name,blocks,"X:\Minecraft\schematics\stairmaster",'minecraft','dark_oak')