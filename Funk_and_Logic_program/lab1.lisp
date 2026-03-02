(defun transform-number (x)
    (cond ((oddp x) (+ x 1))
          ((evenp x) (- x 2))
          (t x)))

(defun process-list (lst)
    (cond ((null lst) nil)
          (t (cons (transform-number (car lst))
                   (process-list (cdr lst))))))

(defun main (lst)
    (process-list lst))  

(princ "Enter list: ")
(finish-output)
(print (main (read)))  
(terpri)  