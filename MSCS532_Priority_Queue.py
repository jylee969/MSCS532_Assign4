import time

class Task:
    """
    Represents an independent job inside the scheduler.
    Bundles together the ID, priority tier, and contextual attributes.
    """
    def __init__(self, task_id, priority, deadline, arrival_time="N/A"):
        self.task_id = task_id
        self.priority = priority
        self.deadline = deadline
        self.arrival_time = arrival_time

    def __repr__(self):
        return f"[ID: {self.task_id}, Priority Weight: {self.priority}]"

class PriorityQueueScheduler:
    """
    Manages elements using an underlying dynamic array (list) acting as a Max-Heap.
    Guarantees that the job with the highest numerical priority stays at index 0.
    """
    def __init__(self):
        # The internal list array holding Task objects
        self.heap = []

    def is_empty(self):
        """Returns True if there are zero tasks left in the scheduler queue"""
        return len(self.heap) == 0

    def insert(self, task):
        """
        Appends a brand-new task to the tail end of the heap array, 
        then ripples it upward to restore proper tree balance.
        Time Complexity: O(log n)
        """
        self.heap.append(task)
        self._percolate_up(len(self.heap) - 1)

    def extract_max(self):
        """
        Removes and handles the highest priority task stationed at the top.
        Replaces the root with the last item and cascades it downward.
        Time Complexity: O(log n)
        """
        if self.is_empty():
            return None
        
        if len(self.heap) == 1:
            return self.heap.pop()
        
        highest_priority_item = self.heap[0]
        # Replace root with the absolute last element in our array representation
        self.heap[0] = self.heap.pop()
        # Shift downwards to correct structural boundaries
        self._sift_down(0)
        
        return highest_priority_item

    def increase_key(self, target_task_id, assigned_priority):
        """
        Searches the priority queue for a specific task ID and safely scales up its priority.
        Triggers a percolation upward check once the value is modified.
        Time Complexity: O(n) for linear search lookup, O(log n) for adjustment.
        """
        target_index = -1
        # Locate the item matching the requested ID
        for current_index, task in enumerate(self.heap):
            if task.task_id == target_task_id:
                target_index = current_index
                break
        
        # Only process adjustments if the target was found and the new weight actually increases it
        if target_index != -1 and assigned_priority > self.heap[target_index].priority:
            self.heap[target_index].priority = assigned_priority
            self._percolate_up(target_index)

    def _percolate_up(self, index):
        """Moves an item higher up the array if it surpasses its parent node's weight"""
        parent_index = (index - 1) // 2
        
        if index > 0 and self.heap[index].priority > self.heap[parent_index].priority:
            # Perform swap operation between child and parent positions
            self.heap[index], self.heap[parent_index] = self.heap[parent_index], self.heap[index]
            # Recursively evaluate the new parent location
            self._percolate_up(parent_index)

    def _sift_down(self, index):
        """Drags a node down the tree representation if its priority is weaker than its children"""
        largest_index = index
        left_child = 2 * index + 1
        right_child = 2 * index + 2
        total_elements = len(self.heap)

        # Check left child relevance
        if left_child < total_elements and self.heap[left_child].priority > self.heap[largest_index].priority:
            largest_index = left_child

        # Check right child relevance
        if right_child < total_elements and self.heap[right_child].priority > self.heap[largest_index].priority:
            largest_index = right_child

        # If a child node is heavier, swap and loop further down the hierarchy
        if largest_index != index:
            self.heap[index], self.heap[largest_index] = self.heap[largest_index], self.heap[index]
            self._sift_down(largest_index)

def execute_scheduler_simulation():
    """
    Driver execution script replicating an active task execution processor.
    Handles queueing data, triggering runtime priority shifts, and resolving workloads.
    """
    print("--- Initializing Dynamic Scheduler Environment Simulation ---")
    system_scheduler = PriorityQueueScheduler()

    # Create dummy tasks representing different applications needing execution
    jobs_list = [
        Task(task_id="Network_Sync", priority=12, deadline="15 mins"),
        Task(task_id="Database_Backup", priority=4, deadline="60 mins"),
        Task(task_id="User_UI_Render", priority=22, deadline="Immediate"),
        Task(task_id="Log_Rotation", priority=8, deadline="120 mins")
    ]

    print("\n[Action] Queueing incoming workloads into priority manager:")
    for job in jobs_list:
        system_scheduler.insert(job)
        print(f" Successfully queued -> {job}")

    print(f"\n[Status] Current structure layout before priority update: {system_scheduler.heap}")

    # Simulate an emergency update demanding more CPU processing power
    print("\n[Alert] Urgent Event! Escalating priority level for 'Database_Backup'...")
    system_scheduler.increase_key("Database_Backup", 35)
    
    print(f"[Status] Layout structure after scaling priority up: {system_scheduler.heap}")

    print("\n[Action] Processing tasks out of scheduler according to priority weight:")
    # Run loop until queue is entirely drained
    while not system_scheduler.is_empty():
        current_job = system_scheduler.extract_max()
        print(f" -> Active Thread Executing: {current_job} (Required Deadline: {current_job.deadline})")
        time.sleep(0.05)  # Quick brief pause mimicking hardware utilization

    print("\n--- Simulation Successfully Terminated: Workload Empty ---")

if __name__ == "__main__":
    execute_scheduler_simulation()