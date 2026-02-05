       
        # NO button configuration
        self.no_button = tk.Button(
            button_frame,
            text="NO",
            font=('Comic Sans MS', 14, 'bold'),
            command=self.no_clicked,
            bg='#FF6B6B',  # Light red
            fg='white',
            relief=tk.RAISED,
            borderwidth=3
        )
        self.no_button.pack(side=tk.LEFT, padx=10)
        
        # Configure rounded borders for buttons
        self.yes_button.configure(borderwidth=4, relief="ridge")
        self.no_button.configure(borderwidth=4, relief="ridge")