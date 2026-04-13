import { useState, useEffect } from 'react';
import { Container, TextField, Button, Table, TableBody, TableCell, TableHead, TableRow, Paper, Typography } from '@mui/material';

export default function App() {
  const [transactions, setTransactions] = useState([]);
  const [formData, setFormData] = useState({ customerName: '', amount: '' });

  // The URL of your local Python server
  const API_URL = "https://citibank-workshop-prep.onrender.com"; 

  // 1. GET Request: Fetch data when the page loads
  const fetchTransactions = async () => {
    try {
      const response = await fetch(API_URL);
      const data = await response.json();
      setTransactions(data);
    } catch (error) {
      console.error("Failed to fetch:", error);
    }
  };

  // Run the fetch function once when the app starts
  useEffect(() => {
    fetchTransactions();
  }, []);

  // 2. POST Request: Send new data to the backend
  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          customerName: formData.customerName,
          amount: parseInt(formData.amount),
          type: "CREDIT",
          status: "COMPLETED"
        })
      });
      // Clear the form and refresh the table
      setFormData({ customerName: '', amount: '' });
      fetchTransactions();
    } catch (error) {
      console.error("Failed to save:", error);
    }
  };

  return (
    <Container maxWidth="md" style={{ marginTop: '50px' }}>
      <Typography variant="h4" gutterBottom>Citibank Transaction Dashboard</Typography>
      
      {/* INPUT FORM */}
      <Paper style={{ padding: '20px', marginBottom: '30px' }}>
        <form onSubmit={handleSubmit} style={{ display: 'flex', gap: '15px' }}>
          <TextField 
            label="Customer Name" 
            variant="outlined" 
            value={formData.customerName}
            onChange={(e) => setFormData({...formData, customerName: e.target.value})}
            required 
          />
          <TextField 
            label="Amount" 
            type="number" 
            variant="outlined" 
            value={formData.amount}
            onChange={(e) => setFormData({...formData, amount: e.target.value})}
            required 
          />
          <Button type="submit" variant="contained" color="primary">Add Transaction</Button>
        </form>
      </Paper>

      {/* DATA TABLE */}
      <Paper>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell><b>Name</b></TableCell>
              <TableCell><b>Amount</b></TableCell>
              <TableCell><b>Type</b></TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {transactions.map((row, index) => (
              <TableRow key={index}>
                <TableCell>{row.customerName}</TableCell>
                <TableCell>${row.amount}</TableCell>
                <TableCell>{row.type}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </Paper>
    </Container>
  );
}