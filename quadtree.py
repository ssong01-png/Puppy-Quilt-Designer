from image_process import color_average, color_error
import heapq
from itertools import count

class Node:
    def __init__(self, x, y, width, height, region):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.region = region
        self.color = color_average(region)
        self.error = color_error(region)
        self.priority = self.error * self.width * self.height
        self.children = []
        
    def subdivide(self):
        if self.width < 2 or self.height < 2:
            return
        mid_w=self.width // 2
        mid_h=self.height // 2
        
        self.children=[
            Node(
                self.x,
                self.y,
                mid_w,
                mid_h,
                self.region[:mid_h, :mid_w]
            ),
            Node(
                self.x + mid_w,
                self.y,
                self.width-mid_w,
                mid_h,
                self.region[:mid_h, mid_w:]
            ),
            Node(
                self.x,
                self.y + mid_h,
                mid_w,
                self.height - mid_h,
                self.region[mid_h:, :mid_w]
            ),
            Node(
                self.x + mid_w,
                self.y + mid_h,
                self.width - mid_w,
                self.height -mid_h,
                self.region[mid_h:, mid_w:]
            )                                  
        ]
    def tree(self, threshold, min_size):
        if self.error <= threshold:
            return
        if self.width < 2 * min_size:
            return
        if self.height < 2 * min_size:
            return
        self.subdivide()
        for child in self.children:
            child.tree(threshold, min_size)
        
    def pieces(self):
        if not self.children:
            return [self]
        list=[]
        
        for child in self.children:
            list.extend(child.pieces())
        return list
    
    def constraint(self, max_pieces, min_size):
        queue=[]
        counter=count()
        heapq.heappush(
            queue, (-self.priority, next(counter), self)
        )
        piece_count=1
        while queue and piece_count+3 <= max_pieces:
            _,_,node = heapq.heappop(queue)
            if node.width < 2 * min_size:
                continue
            if node.height < 2 * min_size:
                continue
            if node.error <= 0:
                continue
            node.subdivide()
            piece_count +=3
            
            for child in node.children:
                heapq.heappush(
                    queue, (-child.priority, next(counter), child)
                )