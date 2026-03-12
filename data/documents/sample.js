/*
 * Sample JavaScript code demonstrating async/await patterns
 * and modern ES6+ features for web development
 */

// Async function to fetch data from API
async function fetchUserData(userId) {
    try {
        const response = await fetch(`https://api.example.com/users/${userId}`);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error fetching user data:', error);
        throw error;
    }
}

// Class for managing todo list
class TodoManager {
    constructor() {
        this.todos = [];
    }
    
    addTodo(task, priority = 'medium') {
        const todo = {
            id: Date.now(),
            task: task,
            priority: priority,
            completed: false
        };
        this.todos.push(todo);
        return todo;
    }
    
    searchTodo(keyword) {
        return this.todos.filter(todo => 
            todo.task.toLowerCase().includes(keyword.toLowerCase())
        );
    }
    
    markComplete(id) {
        const todo = this.todos.find(t => t.id === id);
        if (todo) {
            todo.completed = true;
        }
    }
}

// Arrow function for array operations
const filterAndSort = (array, filterFn, sortFn) => {
    return array.filter(filterFn).sort(sortFn);
};
