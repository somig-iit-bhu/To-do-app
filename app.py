import streamlit as st

if 'tasks' not in st.session_state:
    st.session_state.tasks = []

st.title("TO DO APP")

def print_tasks():
    st.write("## TODAY'S TASKS ARE:")
    for i, task in enumerate(st.session_state.tasks):
        st.write(f"{i+1}. {task}")

print_tasks()

operation = st.selectbox("What do you want to do?", ("Add", "Update", "Delete", "None"))

if operation == "Add":
    new_task = st.text_input("Enter new task")
    if st.button("Add Task"):
        if new_task:
            st.session_state.tasks.append(new_task)
            st.success("Task added!")
        else:
            st.error("Please enter a task.")

elif operation == "Update":
    old_task = st.text_input("Enter task you want to update")
    updated_task = st.text_input("Enter updated task")
    if st.button("Update Task"):
        if old_task in st.session_state.tasks:
            idx = st.session_state.tasks.index(old_task)
            st.session_state.tasks[idx] = updated_task
            st.success("Task updated!")
        else:
            st.error("Task not found!")

elif operation == "Delete":
    task_to_delete = st.text_input("Enter task you want to delete")
    if st.button("Delete Task"):
        if task_to_delete in st.session_state.tasks:
            st.session_state.tasks.remove(task_to_delete)
            st.success("Task deleted!")
        else:
            st.error("Task not found!")

else:
    st.write("Choose an operation above.")

print_tasks()
