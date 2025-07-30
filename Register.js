export default{
    template:`
    <div class="row border">
        <div class = "col" style="height: 650px;">
            <div class="border mx-auto mt-5" style="height: 400px; width: 300px;">
                <div>
                    <h2 class="text-center">Register Form</h2>
                    <div>
                        <label for="email">Enter your Email</label>
                        <input type="text" id="email" v-model="formData.email"> 
                    </div>
                    <div>
                        <label for="username">Enter your Username</label>
                        <input type="text" id="username" v-model="formData.username"> 
                    </div>                   
                    <div>
                        <label for="pass">Enter your Password</label>
                        <input type="password" id="pass" v-model="formData.password">
                    </div>
                    <div>
                        <label for="full_name">Enter your Full Name</label>
                        <input type="text" id="full_name" v-model="formData.full_name"> 
                    </div>
                    <div>
                        <label for="dob">Enter your Date of Birth</label>
                        <input type="text" id="dob" v-model="formData.dob"> 
                    </div>
                    <div>
                        <label for="qualification">Enter your Qualification</label>
                        <input type="text" id="qualification" v-model="formData.qualification"> 
                    </div>                    
                    <div>
                        <button class="btn btn-primary" @click="AddUser">Register</button>
                    </div>
                </div>                
            </div>
        </div>
    </div>
   `,
    data:function(){
        return{
            formData:{
                    email:"",
                    password:"",
                    username:"",
                    full_name:"",
                    dob:"",
                    qualification:""


            }
        }
    },
    methods:{
        AddUser: function(){
            fetch('/api/register',{
                method: 'POST',
                headers:{
                    "Content-Type":'application/json'
                },
                body: JSON.stringify(this.formData) //content goes to backend as json string
            })
            .then(response => response.json())
            .then(data=> {
                alert(data.messages)
                this.$router.push('/login')
            })
        }
    }

}