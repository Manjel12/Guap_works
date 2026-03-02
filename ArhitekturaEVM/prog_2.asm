TITLE CHANGE

DATA Segment
 MYTEXT DB 'Lorem ipsum dolor sit amet consectetur adipisicing elit. Architecto consectetur cum eum facere ad dignissimos esse quia accusantium repudiandae, hic dolore modi fuga nesciunt commodi nihil distinctio quis, ea vero. Also you can be Y, or Z.', 0DH, 0AH, '$'

 L_TEXT = ($ - MYTEXT) - 3
DATA ENDS

ASSUME CS:CODE, DS:DATA

CODE SEGMENT
Start:
 MOV AX, DATA
 MOV DS, AX
 MOV AX, 0

 LEA BX, MYTEXT      
 MOV CX, L_TEXT      

LOOP_F_TO_Z:
 MOV AL, [BX]        

 CMP AL, 'f'         
 JB NEXT_F_TO_Z      

 CMP AL, 'z'         
 JA NEXT_F_TO_Z      

 AND AL, 0DFh        
 MOV [BX], AL        

NEXT_F_TO_Z:
 INC BX              
 LOOP LOOP_F_TO_Z    

 LEA DX, MYTEXT
 MOV AH, 09H
 INT 21H

 LEA BX, MYTEXT  
 MOV CX, L_TEXT  

LOOP_ALL:
 MOV AL, [BX] 

 CMP AL, 'A'         
 JB NEXT_ALL         

 CMP AL, 'Z'         
 JA NEXT_ALL         

 OR AL, 20h          
 MOV [BX], AL        

NEXT_ALL:
 INC BX              
 LOOP LOOP_ALL       

 LEA DX, MYTEXT
 MOV AH, 09H
 INT 21H

 mov AX, 4C00h
 int 21h

CODE ENDS
END START