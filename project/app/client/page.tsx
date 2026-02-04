
// @ts-nocheck
"use client";
import { useEffect, useState } from "react"
import { ClientController } from "../controller/ClientController"
import { Button, Card, Col, message, Row } from "antd";
import Nav from "../layout/Nav";
import DialogClient from "../dialog/DialogClient";

export default function Client(){
    const [jd, setJd] = useState(null)
    const [openDialog, setIsOpenDialog] = useState(null)
    useEffect(()=>{
        const params = new URLSearchParams(window.location.search);
        const id = params.get("id");
        new ClientController().getJDById(id)
        .then(res=>{
            setJd(res.data)
        })
    },[])
    return (
        <div>
            <Nav></Nav>
            <Row gutter={[16, 16]}>
                <Col style={{width:"100%"}} justify="center" align="middle">
                    <Card title={jd?.jd?.title} style={{ width: "80%" }}>
                        <Button  onClick={() => setIsOpenDialog(true)} type="primary"  style={{width:"100%", marginBottom:"10px"}}>SEND CV</Button>
                        <iframe 
                        src={`data:application/pdf;base64,${jd?.base_64_jd}`}
                        width="100%" 
                        height="600px"
                        >
                        </iframe>
                    </Card>
                </Col>
            </Row>
            <DialogClient
                isOpen={openDialog}
                idJd = {jd?.jd?.id}
                closeDialog={()=>setIsOpenDialog(false)}
            >
            </DialogClient>
        </div>
    )
}