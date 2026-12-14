import numpy as np

def simple_conv2d(input_matrix: np.ndarray, kernel: np.ndarray, padding: int, stride: int):
    input_height, input_width = input_matrix.shape
    kernel_height, kernel_width = kernel.shape

    oHeight=np.floor((input_height+2*padding-kernel_height)/stride)+1
    oWidth=np.floor((input_width+2*padding-kernel_width)/stride)+1
    for layer in range(padding):
        c=[[0] for _ in range(input_height)]
        r=[0 for _ in range(input_width+2)]
        input_matrix=np.column_stack((c,input_matrix))
        input_matrix=np.column_stack((input_matrix,c))
        input_matrix=np.vstack((r,input_matrix))
        input_matrix=np.vstack((input_matrix,r))
        input_height, input_width = input_matrix.shape

    output_matrix=[]
    for row in range(int(oHeight)):
        sums=[]
        for column in range(int(oWidth)):
            portion=input_matrix[int(row*stride):int(row*stride+kernel_height), int(column*stride):int(column*stride+kernel_width)]
            mult=kernel*portion
            sums.append(np.sum(mult))
        output_matrix.append(sums)
    
    return output_matrix
