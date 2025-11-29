valid_pos = {
    # valid block states
    'air_00'           :[[-1,-1],[-1,-1]],
    'full_block_00'    :[[1,1],[1,1]],

    'bottom_slab_00'   :[[-1,-1],[1,1]],
    'top_slab_00'      :[[1,1],[-1,-1]],

    'bottom_trapdoor_00'   :[[-1,-1],[0,0]],
    'top_trapdoor_00'      :[[0,0],[-1,-1]],
    'left_trapdoor_00'   :[[1,-1],[1,-1]],
    'right_trapdoor_00'      :[[-1,1],[-1,1]],

    'bottom_stair_00'  :[[0,0],[1,1]],
    'top_stair_00'     :[[1,1],[0,0]],

    'left_bottom_stair_00'    :[[1,-1],[1,1]],
    'right_bottom_stair_00'   :[[-1,1],[1,1]],
    'left_top_stair_00':[[1,1],[1,-1]],
    'right_top_stair_00':[[1,1],[-1,1]],

    'bottom_outer_left_stair_00':[[0,-1],[1,1]],
    'top_outer_left_stair_00':[[1,1],[0,-1]],
    'bottom_outer_right_stair_00':[[-1,0],[1,1]],
    'top_outer_right_stair_00':[[1,1],[-1,0]],

    'bottom_inner_left_stair_00':[[1,0],[1,1]],
    'top_inner_left_stair_00':[[1,1],[1,0]],
    'bottom_inner_right_stair_00':[[0,1],[1,1]],
    'top_inner_right_stair_00':[[1,1],[0,1]],

    # fix invalid block states
    'air_01':[[0,-1],[-1,-1]],
    'air_02':[[-1,0],[-1,-1]],
    'air_03':[[-1,-1],[0,-1]],
    'air_04':[[-1,-1],[-1,0]],

    'air_05':[[-1,0],[0,-1]],
    'air_06':[[0,-1],[-1,0]],

    'air_07':[[1,-1],[-1,-1]],
    'air_08':[[-1,1],[-1,-1]],
    'air_09':[[-1,-1],[1,-1]],
    'air_10':[[-1,-1],[-1,1]],

    'full_block_01':[[1,0],[0,1]],
    'full_block_02':[[0,1],[1,0]],
    'full_block_03':[[-1,1],[1,0]],

    'bottom_slab_01'   :[[-1,-1],[0,1]],
    'top_slab_01'      :[[0,1],[-1,-1]],
    'bottom_slab_02'   :[[-1,-1],[1,0]],
    'top_slab_02'      :[[1,0],[-1,-1]],

    'bottom_stair_01'  :[[0,0],[1,0]],
    'bottom_stair_02'  :[[0,0],[0,1]],
    'top_stair_01'     :[[0,1],[0,0]],
    'top_stair_02'     :[[1,0],[0,0]],

    'left_trapdoor_01'   :[[0,-1],[0,-1]],
    'right_trapdoor_01'  :[[-1,0],[-1,0]],
    'left_trapdoor_02'   :[[1,-1],[1,0]],
    'right_trapdoor_02'  :[[1,0],[-1,1]],
    'left_trapdoor_03'   :[[1,0],[1,-1]],
    'right_trapdoor_03'  :[[0,1],[-1,1]],
    'left_trapdoor_04'   :[[0,-1],[1,-1]],
    'right_trapdoor_04'  :[[-1,0],[-1,1]],
    'left_trapdoor_05'   :[[1,0],[1,0]],
    'right_trapdoor_05'  :[[0,1],[0,1]],
    'left_trapdoor_06'   :[[1,-1],[0,-1]],
    'right_trapdoor_06'  :[[-1,1],[0,1]],

    'right_trapdoor_07'  :[[-1,1],[-1,0]],
    'left_trapdoor_08'   :[[1,-1],[-1,0]],
    'right_trapdoor_08'  :[[-1,1],[0,-1]],

    'left_bottom_stair_01'    :[[0,-1],[0,0]],
    'right_bottom_stair_01'   :[[-1,0],[0,0]],
    'left_top_stair_01':[[0,0],[0,-1]],
    'right_top_stair_01':[[0,0],[-1,0]],

    'left_bottom_stair_02'    :[[0,-1],[1,0]],
    'right_bottom_stair_02'   :[[-1,0],[0,1]],
    'left_top_stair_02':[[1,0],[0,-1]],
    'right_top_stair_02':[[0,1],[-1,0]],

    'left_bottom_stair_03'    :[[1,-1],[0,0]],
    'right_bottom_stair_03'   :[[-1,1],[0,0]],
    'left_top_stair_03':[[0,0],[1,-1]],
    'right_top_stair_03':[[0,0],[-1,1]],

    'left_bottom_stair_04'    :[[0,-1],[0,1]],
    'right_bottom_stair_04'   :[[-1,0],[1,0]],
    'left_top_stair_04':[[0,1],[0,-1]],
    'right_top_stair_04':[[1,0],[-1,0]],

    'left_bottom_stair_05'    :[[1,-1],[0,1]],

    'left_top_stair_05'       :[[0,1],[1,-1]],

    'center_trapdoor_00':[[0,0],[0,0]],
    'center_trapdoor_01':[[1,-1],[-1,1]],
    'center_trapdoor_02':[[-1,1],[1,-1]],
    'center_trapdoor_03':[[0,-1],[-1,1]],
    'center_trapdoor_04':[[-1,0],[1,-1]],
}

# facing north
block_names = {
    'air'                       :'air',
    'full_block'                :'wooden_planks',
    'bottom_slab'               :'wooden_slab[type=bottom]',
    'top_slab'                  :'wooden_slab[type=top]',
    'bottom_trapdoor'           :'wooden_trapdoor[half=bottom]',
    'top_trapdoor'              :'wooden_trapdoor[half=top]',
    'left_trapdoor'             :'wooden_trapdoor[facing=east,open=true]',
    'right_trapdoor'            :'wooden_trapdoor[facing=west,open=true]',
    'center_trapdoor'           :'wooden_trapdoor[facing=south,open=true]',
    'bottom_stair'              :'wooden_stairs[shape=straight,half=bottom]',
    'top_stair'                 :'wooden_stairs[shape=straight,half=top]',
    'left_bottom_stair'         :'wooden_stairs[shape=straight,half=bottom,facing=west]',
    'right_bottom_stair'        :'wooden_stairs[shape=straight,half=bottom,facing=east]',
    'left_top_stair'            :'wooden_stairs[shape=straight,half=top,facing=west]',
    'right_top_stair'           :'wooden_stairs[shape=straight,half=top,facing=east]',
    'bottom_outer_left_stair'   :'wooden_stairs[half=bottom,shape=outer_left]',
    'top_outer_left_stair'      :'wooden_stairs[half=top,shape=outer_left]',
    'bottom_outer_right_stair'  :'wooden_stairs[half=bottom,shape=outer_right]',
    'top_outer_right_stair'     :'wooden_stairs[half=top,shape=outer_right]',
    'bottom_inner_left_stair'   :'wooden_stairs[half=bottom,shape=inner_left]',
    'top_inner_left_stair'      :'wooden_stairs[half=top,shape=inner_left]',
    'bottom_inner_right_stair'  :'wooden_stairs[half=bottom,shape=inner_right]',
    'top_inner_right_stair'     :'wooden_stairs[half=top,shape=inner_right]',
}