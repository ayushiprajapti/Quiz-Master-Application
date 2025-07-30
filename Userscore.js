export default {
    template: `
        <div class="container mt-4">
            <h2>Quiz Report Card</h2>
            <div class="card p-4 mt-3">
                <h4>{{ quizTitle }}</h4>
                <p><strong>Quiz ID:</strong> {{ quizId }}</p>
                <p><strong>Status:</strong> {{ status }}</p>
                <p><strong>Score:</strong> {{ score }}</p>

                <div v-if="remarks">
                    <p><strong>Your Remarks:</strong></p>
                    <p class="text-muted">{{ remarks }}</p>
                </div>
                <div v-else>
                    <label for="remarks">Remarks:</label>
                    <textarea id="remarks" v-model="newRemarks" class="form-control" rows="3"></textarea>
                    <button @click="submitRemarks" class="btn btn-primary mt-2">Submit Remarks</button>
                </div>

                <div v-if="message" class="alert alert-info mt-2">{{ message }}</div>
            </div>
        </div>
    `,
    data() {
        return {
            quizId: null,
            quizTitle: '',
            status: '',
            score: null,
            remarks: '',
            newRemarks: '',
            message: ''
        };
    },
    mounted() {
        this.fetchReportCard();
    },
    methods: {
        fetchReportCard() {
            fetch(`/api/report_card/${this.$route.params.id}`, {
                method: 'GET',
                headers: {
                    "Authentication-Token": localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data => {
                this.quizId = data.quiz_id;
                this.quizTitle = data.quiz_name;
                this.status = data.status;
                this.score = data.score;
                this.remarks = data.remarks || '';
            })
            .catch(error => {
                console.error("Error fetching report card:", error);
            });
        },
        submitRemarks() {
            fetch(`/api/add_remarks/${this.$route.params.id}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    "Authentication-Token": localStorage.getItem('auth_token')
                },
                body: JSON.stringify({
                    remarks: this.newRemarks
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    this.message = data.error;
                } else {
                    this.message = data.message || "Remarks submitted successfully.";
                    this.remarks = this.newRemarks;  // display entered remarks
                    this.newRemarks = '';            // clear input box
                }
            })
            .catch(error => {
                console.error("Error submitting remarks:", error);
                this.message = "Failed to submit remarks.";
            });
        }
    }
};
