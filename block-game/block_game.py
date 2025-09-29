import tkinter as tk
import random  ## needed for random spike height

# screen size needed
WIDTH, HEIGHT = 800, 400

# setup tkinter window
window = tk.Tk()
window.title('block jump game')
canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg='white')
canvas.pack()

# Block properties
block_width, block_height = 50, 50
block_x, block_y = 50, HEIGHT - block_height - 50
block = canvas.create_rectangle(block_x, block_y, block_x + block_width, block_y + block_height, fill="black")

block_y_velocity = 1
gravity = 1
is_jumping = False

# Ground obstacle
obstacle_width, obstacle_height = 30, 50
obstacle_x = WIDTH
obstacle_y = HEIGHT - obstacle_height - 50
obstacle = canvas.create_rectangle(obstacle_x, obstacle_y, obstacle_x + obstacle_width, obstacle_y + obstacle_height, fill="black")
obstacle_speed = 5


# Flying spike obstacle (hidden until level 15)  
spike_width, spike_height = 30, 30              
spike_x = WIDTH                                
spike_y = random.randint(100, HEIGHT - 150)     
spike = canvas.create_rectangle(spike_x, spike_y, spike_x + spike_width, spike_y + spike_height, fill="red")  
spike_active = False                            

# Score
score = 0
score_text = canvas.create_text(10, 10, anchor="nw", text=f"Score: {score}", font=("Arial", 16))

game_over = False

def reset_game():   
    """Reset all variables to restart the game"""
    global block_y, block_y_velocity, is_jumping, obstacle_x, score, game_over, spike_x, spike_active
 # obsticle speed after 10
if score >= 5: 
    obsticle_speed = 10
    
    # Reset block
    block_y = HEIGHT - block_height - 50
    block_y_velocity = 0
    is_jumping = False
    canvas.coords(block, block_x, block_y, block_x + block_width, block_y + block_height)

    # Reset obstacle
    obstacle_x = WIDTH
    canvas.coords(obstacle, obstacle_x, obstacle_y, obstacle_x + obstacle_width, obstacle_y + obstacle_height)

    # Reset spike
    spike_x = WIDTH
    spike_active = False
    canvas.coords(spike, spike_x, spike_y, spike_x + spike_width, spike_y + spike_height)

    # Reset score
    score = 0
    canvas.itemconfig(score_text, text=f"Score: {score}")

    # Clear "Game Over" text
    canvas.delete("game_over_text")

    # Resume game
    game_over = False
    update_game() # type: ignore

def jump(event):
    """Make the block jump OR reset if game is over"""
    global block_y_velocity, is_jumping, game_over
    if game_over:           
        reset_game()       
    elif not is_jumping:
        block_y_velocity = -15
        is_jumping = True

def update_game():
    """Main game loop"""
    global block_y, block_y_velocity, is_jumping, obstacle_x, score, game_over, spike_x, spike_y, spike_active

    if game_over:
        return

    #  CHANGE BACKGROUND COLOR BASED ON SCORE
    if score < 10:
        canvas.config(bg="white")
    elif score < 20:
        canvas.config(bg="lightblue")
    elif score < 30:
        canvas.config(bg="lightgreen")
    else:
        canvas.config(bg="lightyellow")

    # Block movement
    block_y += block_y_velocity
    block_y_velocity += gravity
    if block_y >= HEIGHT - block_height - 50:
        block_y = HEIGHT - block_height - 50
        is_jumping = False
    canvas.coords(block, block_x, block_y, block_x + block_width, block_y + block_height)

    # Ground obstacle movement
    obstacle_x -= obstacle_speed
    if obstacle_x < -obstacle_width:
        obstacle_x = WIDTH
        score += 1
        canvas.itemconfig(score_text, text=f"Score: {score}")

    canvas.coords(obstacle, obstacle_x, obstacle_y, obstacle_x + obstacle_width, obstacle_y + obstacle_height)

    # Activate flying spikes at level 15   
    if score >= 15:
        spike_active = True

    if spike_active:       
        spike_x -= obstacle_speed + 2  # Slightly faster than ground obstacle
        
        #  MAKE SPIKE FOLLOW BLOCK'S Y POSITION GRADUALLY
        spike_y += (block_y - spike_y) * 0.1  # Smoothly approach block's vertical position
        
        if spike_x < -spike_width:
            spike_x = WIDTH
        canvas.coords(spike, spike_x, spike_y, spike_x + spike_width, spike_y + spike_height)

    # Collision detection
    block_coords = canvas.bbox(block)
    obstacle_coords = canvas.bbox(obstacle)

    # Check ground obstacle collision
    if (block_coords[2] > obstacle_coords[0] and block_coords[0] < obstacle_coords[2] and
        block_coords[3] > obstacle_coords[1] and block_coords[1] < obstacle_coords[3]):
        canvas.create_text(WIDTH/2, HEIGHT/2, text=f"GAME OVER\nFinal Score: {score}", font=("Arial", 24), fill="red", tags="game_over_text")
        game_over = True
        return

    # Check flying spike collision   
    if spike_active:
        spike_coords = canvas.bbox(spike)
        if (block_coords[2] > spike_coords[0] and block_coords[0] < spike_coords[2] and
            block_coords[3] > spike_coords[1] and block_coords[1] < spike_coords[3]):
            canvas.create_text(WIDTH/2, HEIGHT/2, text=f"GAME OVER\nFinal Score: {score}", font=("Arial", 24), fill="red", tags="game_over_text")
            game_over = True
            return

    # Loop
    window.after(30, update_game)

# Bind jump/reset
window.bind("<space>", jump)

# Start
update_game()
window.mainloop()